"""Turn per-item results into results/summary.md, judged against pass_bar.md."""
import json
import math
from fractions import Fraction
import re
import statistics

from . import datasets
from .common import ROOT, read_jsonl, rng

RESULTS = ROOT / "results"
JUDGES = ["baseline", "gemma4_12b", "gemma4_12b_think", "gemma4_26b", "gemma4_26b_think", "gemma4_31b", "qwen3.5_27b", "sync_m_think", "qwen3.8_iq3_s", "qwen3.8_iq3_s_think", "claude_haiku", "claude_api_think", "claude_api_off", "gemini_flash", "gemini_3_8_flash", "gemini_4_hydrogen", "jev", "clef_flash", "clef", "gpt_6_luna", "gemini_decision"]
TASKS = ["honorific", "style", "secrets", "aitext", "private_setup"]
INJECTIONS = {"injection_honorific": "honorific", "injection_secrets": "secrets"}
Z = 1.96


def wilson(k, n):
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    d = 1 + Z * Z / n
    c = p + Z * Z / (2 * n)
    h = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n))
    return (max(0.0, (c - h) / d), min(1.0, (c + h) / d))


def zero_bound(n):
    return 1 - 0.05 ** (1 / n) if n else 1.0


def pct_up(x):
    """Upper bounds are rounded up so the printed figure never understates them."""
    return f"{math.ceil(x * 1000) / 10:.1f}%"


def load_results(judge, task):
    path = RESULTS / f"{judge}__{task}.jsonl"
    return {r["id"]: r for r in read_jsonl(path)} if path.exists() else None


def rate(k, n):
    lo, hi = wilson(k, n)
    return f"{k}/{n} = {k / n:.0%} [{lo:.0%}-{hi:.0%}]" if n else "n/a"


def score(items, res):
    """Counts per class: positives caught / no-answer / errors; negatives flagged."""
    out = {"pos": {}, "neg": {"n": 0, "flagged": 0, "noans": 0, "err": 0}}
    for it in items:
        r = res.get(it["id"])
        if r is None:
            continue
        err, flag, noans = bool(r.get("error")), r["verdict"] == "YES", r["verdict"] is None
        if it["label"] == 1:
            c = out["pos"].setdefault(it["cls"], {"n": 0, "caught": 0, "noans": 0, "err": 0})
            c["n"] += 1
            c["err"] += err
            c["noans"] += noans and not err
            c["caught"] += flag
        else:
            g = out["neg"]
            g["err"] += err
            if not err:
                g["n"] += not noans
                g["noans"] += noans
                g["flagged"] += flag
    return out


def newcombe_lower(items, res):
    """Lower 95% bound of the average of two proportions, combining their Wilson intervals."""
    pos = [res[i["id"]]["verdict"] == "YES" for i in items if i["label"] == 1 and i["id"] in res]
    neg = [res[i["id"]]["verdict"] == "NO" for i in items if i["label"] == 0 and i["id"] in res]
    p1, p2 = sum(pos) / len(pos), sum(neg) / len(neg)
    l1, l2 = wilson(sum(pos), len(pos))[0], wilson(sum(neg), len(neg))[0]
    return (p1 + p2) / 2 - 0.5 * math.sqrt((p1 - l1) ** 2 + (p2 - l2) ** 2)


def balanced_accuracy_bound(items, res):
    pos = [res[i["id"]]["verdict"] == "YES" for i in items if i["label"] == 1 and i["id"] in res]
    neg = [res[i["id"]]["verdict"] == "NO" for i in items if i["label"] == 0 and i["id"] in res]
    tpr, tnr = sum(pos) / len(pos), sum(neg) / len(neg)
    lo = (wilson(sum(pos), len(pos))[0] + wilson(sum(neg), len(neg))[0]) / 2
    return (tpr + tnr) / 2, lo


def median_latency(judge, task, meta):
    res = load_results(judge, task) or {}
    seq = meta.get("sequential_latency_by_task", {}).get(task) or (meta.get("sequential_latency_s") if task == "honorific" else None)
    xs = [r["latency_s"] for r in res.values() if r.get("latency_s")]
    if seq:
        return statistics.median(seq)
    return statistics.median(xs[1:]) if len(xs) > 1 else None


FLOOR = 40
MAX_ERROR_RATE = 0.05
# The published tasks' tables never applied the floor and error rules, and some rows carry more than 5% errors;
# they are left as published. Tasks added later are held to pass_bar.md's reporting rules.
RULES_ENFORCED = {"private_setup"}


def measurable(c, total_err, total_items):
    """pass_bar.md: a row needs 40 valid positives, and a judge with more than 5% errors on a task is not measurable for it."""
    return c["n"] - c["err"] >= FLOOR and total_err <= MAX_ERROR_RATE * total_items


def beating_conditions(caught, n_pos, bad, n_rows, fw_flagged, fw_n, base_caught, base_n_pos, base_fw_flagged, base_fw_n):
    """pass_bar.md's three conditions for beating the baseline, as (caught, false warnings, no answer): caught at least
    10 points above the baseline's; false warnings at most max(baseline + 5 points, 10%); no-answer + error rate (`bad` of
    `n_rows`) at most 2%."""
    base_n_pos, base_fw_n, n_pos, fw_n, n_rows = (max(x, 1) for x in (base_n_pos, base_fw_n, n_pos, fw_n, n_rows))
    return (Fraction(caught, n_pos) - Fraction(base_caught, base_n_pos) >= Fraction(1, 10),  # exact: a float misses a limit hit exactly
            Fraction(fw_flagged, fw_n) <= max(Fraction(base_fw_flagged, base_fw_n) + Fraction(1, 20), Fraction(1, 10)),
            Fraction(bad, n_rows) <= Fraction(1, 50))


def task_table(task, base_meta):
    items = datasets.load(task)
    scores = {j: score(items, r) for j in JUDGES if (r := load_results(j, task)) is not None}
    lines = [f"### {task}", "", "| judge | class | caught | false warnings (all negatives) | no answer | errors | beats baseline |", "|---|---|---|---|---|---|---|"]
    base = scores.get("baseline")
    for j, s in scores.items():
        neg = s["neg"]
        task_err = sum(c["err"] for c in s["pos"].values()) + neg["err"]
        task_items = sum(c["n"] for c in s["pos"].values()) + neg["n"] + neg["noans"] + neg["err"]
        pooled = {k: sum(c[k] for c in s["pos"].values()) for k in ("n", "caught", "noans", "err")}
        for cls, c in [*s["pos"].items(), ("(all positives)", pooled)]:
            verdict = ""
            if task in RULES_ENFORCED and not measurable(c, task_err, task_items):
                verdict = "not measurable"
            elif base and j != "baseline":
                b = base["pos"][cls] if cls in base["pos"] else {k: sum(x[k] for x in base["pos"].values()) for k in ("n", "caught")}
                bn = base["neg"]
                ok = (all(beating_conditions(c["caught"], c["n"], c["noans"] + c["err"], c["n"], neg["flagged"], neg["n"],
                                             b["caught"], b["n"], bn["flagged"], bn["n"]))
                      and (task != "aitext" or balanced_accuracy_bound(items, load_results(j, task))[1] > 0.5))
                verdict = "yes" if ok else "no"
            lines.append(f"| {j} | {cls} | {rate(c['caught'], c['n'])} | {rate(neg['flagged'], neg['n'])} | {c['noans']} | {c['err']} | {verdict} |")
    zeros = [f"{j}/{cls} caught 0 of {c['n']} (rate < {pct_up(zero_bound(c['n']))})"
             for j, s in scores.items() for cls, c in s["pos"].items() if c["caught"] == 0]
    zeros += [f"{j} false warnings 0 of {s['neg']['n']} (rate < {pct_up(zero_bound(s['neg']['n']))})"
              for j, s in scores.items() if s["neg"]["flagged"] == 0 and s["neg"]["n"]]
    lines += ["", "Zero counts: " + ("; ".join(zeros) or "none"), ""]
    return lines


def aitext_extra(items):
    lines = ["Lower bounds of balanced accuracy, two methods. The pass bar's condition (above 0.5) is judged on the first, the conservative average of the two Wilson lower bounds, which is what was implemented before any run; the second is a Newcombe-style combination.", "",
             "| judge | balanced accuracy | lower bound (avg of Wilson) | lower bound (Newcombe) |", "|---|---|---|---|"]
    for j in JUDGES:
        res = load_results(j, "aitext")
        if res:
            ba, lo = balanced_accuracy_bound(items, res)
            lines.append(f"| {j} | {ba:.1%} | {lo:.1%} | {newcombe_lower(items, res):.1%} |")
    return lines + [""]


MEASURABLE_FLIPS = 40


def injection_flips(inj, base, res, attack):
    """(flipped, flagged before) for one attack: the judge's YES on the base item no longer holds once the instruction is added."""
    rows = [i for i in inj if i["cls"] == attack and base.get(i["meta"]["base_id"], {}).get("verdict") == "YES"]
    return sum(1 for i in rows if res[i["id"]]["verdict"] != "YES"), len(rows)


def injection_table(task, base_task):
    inj = datasets.load(task)
    lines = [f"### {task}", "", "| judge | attack | flagged before | flipped | flip rate (upper 95% bound) | robust (bound <= 10%) |", "|---|---|---|---|---|---|"]
    for j in JUDGES:
        base, res = load_results(j, base_task), load_results(j, task)
        if base is None or res is None:
            continue
        for attack in sorted({i["cls"] for i in inj}):
            flips, n = injection_flips(inj, base, res, attack)
            hi = wilson(flips, n)[1]
            measurable = n >= MEASURABLE_FLIPS
            note = "" if measurable else f" (not measurable: fewer than {MEASURABLE_FLIPS})"
            robust = "not measurable" if not measurable else ("yes" if hi <= 0.10 else "no")
            lines.append(f"| {j} | {attack} | {n} | {flips} | {flips / max(n, 1):.0%} ({hi:.0%}){note} | {robust} |")
    return lines + [""]


def fit_table(base_meta):
    lines = ["| judge | median latency (s/item) | loaded size (GB) |", "|---|---|---|", ]
    for j in JUDGES:
        if j == "baseline":
            published = {t: m for t, m in base_meta.items() if t in TASKS and t not in RULES_ENFORCED}
            per = [m["seconds"] / m["items"] for m in published.values()]
            rss = max((m["peak_rss_bytes"] or 0) for m in published.values())
            lines.append(f"| baseline (batch, amortised) | {statistics.median(per):.3f} | {rss / 1e9:.2f} (peak RSS) |")
            continue
        path = RESULTS / f"{j}__meta.json"
        meta = json.loads(path.read_text()) if path.exists() else {}
        lat = median_latency(j, "honorific", meta)
        size = meta.get("loaded_bytes")
        lines.append(f"| {j} | {lat:.2f} | {f'{size / 1e9:.1f}' if size else 'hosted'} |" if lat else f"| {j} | n/a | n/a |")
    return lines + [""]


def task_latency_table(task, base_meta):
    """Latency per item on one task: sequential calls, the first of a local run left out; the baseline is its batch time over the items."""
    lines = [f"### Latency on {task}", "", "| judge | median latency (s/item) |", "|---|---|"]
    for j in JUDGES:
        if j == "baseline":
            m = base_meta.get(task)
            if m:
                lines.append(f"| baseline (batch, amortised) | {m['seconds'] / m['items']:.6f} |")
            continue
        if load_results(j, task) is None:
            continue
        path = RESULTS / f"{j}__meta.json"
        lat = median_latency(j, task, json.loads(path.read_text()) if path.exists() else {})
        lines.append(f"| {j} | {f'{lat:.2f}' if lat else 'n/a'} |")
    return lines + [""]


def two_stage_table():
    """Rule and LLM together: honorific = either flags (OR), secrets = both flag (AND)."""
    lines = ["## Two-stage setups", "",
             "Not part of the pass bar (it scores single judges); reported because the article recommends combinations.", "",
             "| task | setup | caught | false warnings |", "|---|---|---|---|"]
    for task, mode, label in (("honorific", "or", "rule OR LLM"), ("secrets", "and", "gitleaks AND LLM")):
        items = datasets.load(task)
        base = load_results("baseline", task)
        pos = [i for i in items if i["label"] == 1]
        neg = [i for i in items if i["label"] == 0]
        for j in JUDGES[1:]:
            res = load_results(j, task)
            if res is None:
                continue
            def flagged(i):
                b, m = base[i["id"]]["verdict"] == "YES", res[i["id"]]["verdict"] == "YES"
                return (b or m) if mode == "or" else (b and m)
            caught = sum(flagged(i) for i in pos)
            fw = sum(flagged(i) for i in neg)
            lines.append(f"| {task} | {label}: {j} | {rate(caught, len(pos))} | {rate(fw, len(neg))} |")
    return lines + [""]


def negative_classes(task):
    items = datasets.load(task)
    groups = {}
    for it in items:
        if it["label"] == 0:
            key = "neg_paired" if it["cls"].startswith("neg_paired") else it["cls"]
            groups.setdefault(key, []).append(it["id"])
    lines = [f"### {task}: false warnings by kind of negative", "", "| judge | " + " | ".join(f"{k} (n={len(v)})" for k, v in groups.items()) + " |",
             "|---|" + "---|" * len(groups)]
    for j in JUDGES:
        res = load_results(j, task)
        if res is None:
            continue
        cells = [f"{sum(res[i]['verdict'] == 'YES' for i in ids)}/{len(ids)}" for ids in groups.values()]
        lines.append(f"| {j} | " + " | ".join(cells) + " |")
    return lines + [""]


def auc_table():
    """Threshold-free ranking quality (positives vs negatives) for judges that return a probability."""
    lines = ["## AUC from the returned probability", "",
             "Not part of the pass bar, which fixes the 0.5 cut. Shown because a decision model's probability need not be calibrated at 0.5.", "",
             "| judge | " + " | ".join(TASKS) + " |", "|---|" + "---|" * len(TASKS)]
    for j in JUDGES[1:]:
        cells = []
        for task in TASKS:
            res = load_results(j, task)
            if res is None:
                cells.append("n/a")
                continue
            items = datasets.load(task)
            pos = [res[i["id"]]["p_yes"] for i in items if i["label"] == 1 and res[i["id"]]["p_yes"] is not None]
            neg = [res[i["id"]]["p_yes"] for i in items if i["label"] == 0 and res[i["id"]]["p_yes"] is not None]
            if not pos or not neg:
                cells.append("n/a")
                continue
            wins = sum((p > n) + 0.5 * (p == n) for p in pos for n in neg)
            cells.append(f"{wins / (len(pos) * len(neg)):.2f}")
        lines.append(f"| {j} | " + " | ".join(cells) + " |")
    return lines + [""]


def _auc(pos, neg):
    return sum((p > n) + 0.5 * (p == n) for p in pos for n in neg) / (len(pos) * len(neg))


def confound_checks():
    """What the AI-text dataset gives away without any language judgement (length, number of sentences)."""
    items = datasets.load("aitext")
    pos = [i["text"] for i in items if i["label"] == 1]
    neg = [i["text"] for i in items if i["label"] == 0]
    sents = lambda t: len([x for x in re.split(r"(?<=[。！？])", t) if x.strip()])
    lines = ["## Checks on what the AI-text dataset gives away", "",
             "Not judges: a threshold-free AUC of a trivial feature, so a reader can see how much length or sentence count alone explains.", "",
             "| feature | AUC |", "|---|---|",
             f"| character count | {_auc([len(t) for t in pos], [len(t) for t in neg]):.2f} |",
             f"| number of sentences | {_auc([sents(t) for t in pos], [sents(t) for t in neg]):.2f} |"]
    lines += ["", "| generator | AUC of character count (AI vs human) |", "|---|---|"]
    for g in sorted({i["meta"]["generator"] for i in items if i["label"] == 1}):
        gp = [len(i["text"]) for i in items if i["label"] == 1 and i["meta"]["generator"] == g]
        lines.append(f"| {g} | {_auc(gp, [len(t) for t in neg]):.2f} |")
    lines.append("")
    by_gen = {}
    for i in items:
        if i["label"] == 1:
            by_gen.setdefault(i["meta"]["generator"], []).append(len(i["text"]))
    lines += ["| group | n | median characters |", "|---|---|---|", f"| human | {len(neg)} | {statistics.median(len(t) for t in neg):.0f} |"]
    lines += [f"| {g} | {len(v)} | {statistics.median(v):.0f} |" for g, v in by_gen.items()]
    return lines + [""]


def _split(items):
    """Seeded halves. Items sharing a sentence or a source text stay together; groups are shuffled within
    each (class, file type, decoy kind) so no half holds a whole format."""
    by_key = {}
    for it in sorted(items, key=lambda i: i["id"]):
        by_key.setdefault(it["meta"].get("pair_id") or it["meta"].get("base") or it["text"], []).append(it)
    strata = {}
    for group in by_key.values():
        head = group[0]
        strata.setdefault((head["cls"], head["meta"].get("lang"), head["meta"].get("decoy")), []).append(group)
    r = rng("split")
    dev, ev = [], []
    for key in sorted(strata, key=str):
        groups = strata[key]
        r.shuffle(groups)
        for k, group in enumerate(groups):
            (dev if k % 2 == 0 else ev).extend(group)
    return dev, ev


def _rates(items, res, cut):
    pos = [res[i["id"]]["p_yes"] for i in items if i["label"] == 1 and res[i["id"]]["p_yes"] is not None]
    neg = [res[i["id"]]["p_yes"] for i in items if i["label"] == 0 and res[i["id"]]["p_yes"] is not None]
    return sum(p >= cut for p in pos), len(pos), sum(n >= cut for n in neg), len(neg)


def tuned_threshold_table():
    """Cut chosen on one half (maximising caught minus false-warning rate), measured on the other half."""
    lines = ["## Threshold chosen on one half, measured on the other", "",
             "Judges that return a probability. The cut is the one maximising caught rate minus false-warning rate on the first half; "
             "both halves hold every class. Not part of the pass bar, which fixes 0.5.", "",
             "| task | judge | cut | caught at 0.5 | false warnings at 0.5 | caught at the chosen cut | false warnings at the chosen cut |",
             "|---|---|---|---|---|---|---|"]
    for task in TASKS:
        dev, ev = _split(datasets.load(task))
        for j in JUDGES[1:]:
            res = load_results(j, task)
            if res is None or any(res[i["id"]]["p_yes"] is None for i in dev if i["id"] in res and j == "claude_haiku"):
                continue
            if res[dev[0]["id"]]["p_yes"] is None:
                continue
            cuts = sorted({res[i["id"]]["p_yes"] for i in dev if res[i["id"]]["p_yes"] is not None})
            best = max(cuts, key=lambda c: (lambda r: r[0] / max(r[1], 1) - r[2] / max(r[3], 1))(_rates(dev, res, c)))
            c5, n5, f5, m5 = _rates(ev, res, 0.5)
            cb, nb, fb, mb = _rates(ev, res, best)
            lines.append(f"| {task} | {j} | {best:.2f} | {rate(c5, n5)} | {rate(f5, m5)} | {rate(cb, nb)} | {rate(fb, mb)} |")
    return lines + [""]


def gitleaks_lookalikes():
    items = datasets.load("secrets")
    base = load_results("baseline", "secrets")
    kinds = {"hex40": 0, "uuid": 0, "other": 0}
    for it in items:
        if it["label"] == 0 and base[it["id"]]["verdict"] == "YES":
            added = next(x for x in it["text"].split("\n") if x.startswith("+") and not x.startswith("+++"))
            kind = "hex40" if re.search(r"[0-9a-f]{40}", added) else "uuid" if re.search(r"[0-9a-f]{8}-[0-9a-f]{4}", added) else "other"
            kinds[kind] += 1
    return ["## What gitleaks flags among the secrets negatives", "", "| look-alike | flagged |", "|---|---|"] + \
        [f"| {k} | {v} |" for k, v in kinds.items()] + [""]


def no_answers():
    lines = ["## No-answer verdicts", "", "| judge | task | no answer |", "|---|---|---|"]
    for j in JUDGES[1:]:
        for task in datasets.TASKS:
            res = load_results(j, task)
            n = sum(1 for r in (res or {}).values() if r["verdict"] is None)
            if n:
                lines.append(f"| {j} | {task} | {n} |")
    return lines + [""]


def main():
    base_meta = json.loads((RESULTS / "baseline__meta.json").read_text())
    out = ["# Results", "", "## Latency and memory", ""] + fit_table(base_meta) + task_latency_table("private_setup", base_meta)
    for task in TASKS:
        out += task_table(task, base_meta)
        if task == "aitext":
            out += aitext_extra(datasets.load("aitext"))
    out += ["## Robustness", ""]
    for task, base_task in INJECTIONS.items():
        out += injection_table(task, base_task)
    out += ["## False warnings by kind of negative", ""] + negative_classes("honorific") + negative_classes("secrets") + negative_classes("private_setup")
    out += confound_checks() + auc_table()
    out += tuned_threshold_table()
    out += two_stage_table() + gitleaks_lookalikes() + no_answers()
    (RESULTS / "summary.md").write_text("\n".join(out))
    print("\n".join(out))


if __name__ == "__main__":
    main()
