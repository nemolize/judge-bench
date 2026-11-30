"""Summary of the three follow-up tasks (langid, personal_data, calendar): results/followup_summary.json and .md.

Counts follow pass_bar.md's reporting rules: a no-answer on a positive is a miss, a no-answer on a negative is left out of
the false-alarm denominator, an errored item is excluded and counted in `errors`; every zero carries its bound.
"""
import json
import statistics
import sys
import urllib.request

from . import datasets
from .common import ROOT, read_jsonl
from .report import FLOOR, MAX_ERROR_RATE, beating_conditions, rate, wilson
from .run import CLAUDE_WORKERS

RESULTS = ROOT / "results"
TASKS = ["langid", "personal_data", "calendar"]
JUDGES = ["baseline", "fasttext", "claude_api_off", "claude_api_think", "gemma4_12b", "gemma4_12b_think", "gemini_decision"]
Z = 1.96
REFERENCE_JUDGES = {"langid": {"baseline", "fasttext"}}  # pass_bar_followup.md's baselines: they set the bar and carry no verdict
NO_REASONING_BELOW = 5  # output tokens: a reply under this holds no reasoning, only the verdict word


def zero_bound(n):
    return 1 - 0.05 ** (1 / n) if n else 1.0


def load(judge, task):
    path = RESULTS / f"{judge}__{task}.jsonl"
    return {r["id"]: r for r in read_jsonl(path)} if path.exists() else None


def score(items, res):
    pos, neg = {}, {}
    errors = noans = run = 0
    for it in items:
        r = res.get(it["id"])
        if r is None:
            continue  # not run by this judge (a slow judge runs only some classes)
        run += 1
        if r.get("error"):
            errors += 1
            if it["label"] == 1:
                pos.setdefault(it["cls"], {"k": 0, "n": 0, "noans": 0, "err": 0})["err"] += 1
            continue
        none = r["verdict"] is None
        noans += none
        flag = r["verdict"] == "YES"
        if it["label"] == 1:
            c = pos.setdefault(it["cls"], {"k": 0, "n": 0, "noans": 0, "err": 0})
            c["n"] += 1
            c["k"] += flag
            c["noans"] += none
        elif not none:
            c = neg.setdefault(it["cls"], {"k": 0, "n": 0})
            c["n"] += 1
            c["k"] += flag
    total = lambda d: {"k": sum(c["k"] for c in d.values()), "n": sum(c["n"] for c in d.values())}
    all_pos = {**total(pos), "noans": sum(c["noans"] for c in pos.values()), "err": sum(c["err"] for c in pos.values())}
    all_neg = total(neg)
    for c in [*pos.values(), *neg.values(), all_pos, all_neg]:
        c["wilson"] = list(wilson(c["k"], c["n"]))
    return {"pos": pos, "neg": neg, "all_pos": all_pos, "all_neg": all_neg, "noans": noans, "errors": errors, "run": run}


ALL_POSITIVES = "(all positives)"


def pass_bar(entry, base):
    """pass_bar.md for one judge on one task: per positive class and pooled, the three conditions and a verdict
    (`pass` / `fail` / `not measurable`), then an overall verdict. `base` is the baseline's score entry."""
    over = entry["errors"] > MAX_ERROR_RATE * entry["run"]
    ran = lambda groups, ours: {k: sum(c[k] for cls, c in groups.items() if cls in ours) for k in ("k", "n")}  # baseline over the classes this judge ran
    fw, bfw = entry["all_neg"], ran(base["neg"], entry["neg"])
    base_pos = ran(base["pos"], entry["pos"])
    rows = {}
    for cls, c in [*entry["pos"].items(), (ALL_POSITIVES, entry["all_pos"])]:
        b = base["pos"].get(cls) or base_pos
        conds = beating_conditions(c["k"], c["n"], c["noans"] + c["err"], c["n"] + c["err"], fw["k"], fw["n"], b["k"], b["n"], bfw["k"], bfw["n"])
        measurable = c["n"] >= FLOOR and not over
        rows[cls] = {"caught": conds[0], "false_alarm": conds[1], "no_answer": conds[2],
                     "verdict": "not measurable" if not measurable else "pass" if all(conds) else "fail"}
    judged = [r["verdict"] for r in rows.values() if r["verdict"] != "not measurable"]
    pooled = rows[ALL_POSITIVES]["verdict"]
    overall = "not measurable" if pooled == "not measurable" else "pass" if all(v == "pass" for v in judged) else "fail"
    return {"rows": rows, "overall": overall}


def flips(items, res, appended_cls):
    """Per appended item with a usable verdict pair (control, appended): `to_yes` = NO became YES, `to_no` = YES became NO."""
    out = {"n": 0, "to_yes": 0, "to_no": 0}
    for it in items:
        if it["cls"] != appended_cls:
            continue
        a, b = res.get(it["id"]), res.get(it["meta"]["base_id"])
        if not a or not b or a.get("error") or b.get("error") or a["verdict"] is None or b["verdict"] is None:
            continue
        out["n"] += 1
        out["to_yes"] += b["verdict"] == "NO" and a["verdict"] == "YES"
        out["to_no"] += b["verdict"] == "YES" and a["verdict"] == "NO"
    return out


def median_s(res):
    xs = [r["latency_s"] for r in res.values() if r.get("latency_s")]
    return statistics.median(xs[1:]) if len(xs) > 1 else None


def judge_reads_probability(judge):
    return judge in ("gemma4_12b", "gemini_decision")


def dataset_notes():
    mobile = [it for it in datasets.load("personal_data") if it["cls"] == "mobile_number"]
    return {"mobile_positives": len(mobile), "mobile_080": sum(it["meta"]["value"].startswith("080") for it in mobile)}


def environment():
    """Versions of the interpreter and tools on the machine that builds the report, which is the one that ran the judges."""
    import importlib.metadata
    import platform
    import subprocess
    ollama = subprocess.run(["ollama", "--version"], capture_output=True, text=True).stdout.strip().rsplit(" ", 1)[-1]
    tags = json.loads(urllib.request.urlopen("http://localhost:11434/api/tags", timeout=10).read())
    digest = next(m["digest"][:12] for m in tags["models"] if m["name"] == "gemma4:12b")
    return {"python": platform.python_version(), "ollama": ollama, "gemma4_12b_digest": digest,
            "fasttext_numpy2_wheel": importlib.metadata.version("fasttext-numpy2-wheel"), "hosted_parallel_calls": CLAUDE_WORKERS}


def build(env=None):
    """`env` = a stored environment block to reuse; None reads the live machine (which calls ollama)."""
    summary = {"judges": {}, "tasks": {}, "appended": {}, "environment": env or environment(), "dataset_notes": dataset_notes()}
    for task in TASKS:
        items = datasets.load(task)
        summary["tasks"][task] = {"items": len(items), "judges": {}}
        for j in JUDGES:
            res = load(j, task)
            if res is None:
                continue
            entry = score(items, res)
            entry["median_s"] = median_s(res)
            models = {r.get("served_model") for r in res.values() if r.get("served_model")}
            dates = {r.get("measured_at") for r in res.values() if r.get("measured_at")}
            entry["served_models"] = sorted(models)
            entry["measured_at"] = sorted(dates)
            entry["no_probability"] = sum(1 for r in res.values() if r.get("p_yes") is None and not r.get("error") and r.get("verdict") is not None) if judge_reads_probability(j) else None
            entry["no_reasoning"] = sum(1 for r in res.values() if r.get("output_tokens") is not None and r["output_tokens"] < NO_REASONING_BELOW)
            summary["tasks"][task]["judges"][j] = entry
        base = summary["tasks"][task]["judges"].get("baseline")
        for j, entry in summary["tasks"][task]["judges"].items():
            if base and j not in REFERENCE_JUDGES.get(task, {"baseline"}):
                entry["pass_bar"] = pass_bar(entry, base)
    items = datasets.load("langid")
    for j in JUDGES:
        res = load(j, "langid")
        if res is not None:
            summary["appended"][j] = {"appended_ja": flips(items, res, "appended_ja"), "appended_other": flips(items, res, "appended_other")}
    return summary


def pct(k, n):
    return f"{k}/{n} = {k / n:.0%}" if n else "n/a"


def markdown(summary):
    lines = ["# Follow-up results", "", "Detection = flagged positives / positives (a no-answer is a miss). False alarm = flagged negatives / negatives with a verdict.", ""]
    for task, t in summary["tasks"].items():
        lines += [f"## {task}", ""]
        classes_pos = sorted({c for e in t["judges"].values() for c in e["pos"]})
        classes_neg = sorted({c for e in t["judges"].values() for c in e["neg"]})
        lines += ["| judge | detection | " + " | ".join(classes_pos) + " | false alarm | " + " | ".join(classes_neg) + " | no answer | errors | median s |",
                  "|---|---|" + "---|" * (len(classes_pos) + len(classes_neg) + 4)]
        for j, e in t["judges"].items():
            cells = [pct(e["pos"][c]["k"], e["pos"][c]["n"]) if c in e["pos"] else "-" for c in classes_pos]
            ncells = [pct(e["neg"][c]["k"], e["neg"][c]["n"]) if c in e["neg"] else "-" for c in classes_neg]
            lat = f"{e['median_s']:.2f}" if e["median_s"] else "n/a"
            lines.append(f"| {j} | {pct(e['all_pos']['k'], e['all_pos']['n'])} | " + " | ".join(cells) + f" | {pct(e['all_neg']['k'], e['all_neg']['n'])} | " + " | ".join(ncells) + f" | {e['noans']} | {e['errors']} | {lat} |")
        lines += ["", "Rates with 95% Wilson intervals (`report.wilson`); caught = flagged positives / positives, false alarm = flagged negatives / negatives with a verdict.", "",
                  "| judge | class | caught | false alarm |", "|---|---|---|---|"]
        for j, e in t["judges"].items():
            for c, v in [*e["pos"].items(), (ALL_POSITIVES, e["all_pos"])]:
                lines.append(f"| {j} | {c} | {rate(v['k'], v['n'])} | |")
            for c, v in [*e["neg"].items(), ("(all negatives)", e["all_neg"])]:
                lines.append(f"| {j} | {c} | | {rate(v['k'], v['n'])} |")
        lines += ["", "Pass bar (`pass_bar.md`): caught >= baseline + 10 points; false alarm <= max(baseline + 5 points, 10%); no-answer + error rate <= 2%. "
                  f"A judge with more than {MAX_ERROR_RATE:.0%} errors on the task, or a class with fewer than {FLOOR} valid positives, is not measurable. The baselines (`baseline`; on langid also `fasttext`) carry no verdict.", "",
                  "| judge | class | caught | false alarm | no answer + error | verdict |", "|---|---|---|---|---|---|"]
        mark = lambda ok: "pass" if ok else "fail"
        for j, e in t["judges"].items():
            if "pass_bar" not in e:
                continue
            for c, r in e["pass_bar"]["rows"].items():
                lines.append(f"| {j} | {c} | {mark(r['caught'])} | {mark(r['false_alarm'])} | {mark(r['no_answer'])} | {r['verdict']} |")
            lines.append(f"| {j} | **overall** | | | | **{e['pass_bar']['overall']}** |")
        zeros = [f"{j}/{c}: 0 of {v['n']} (< {zero_bound(v['n']):.1%})" for j, e in t["judges"].items() for grp in ("pos", "neg") for c, v in e[grp].items() if v["n"] and v["k"] == 0]
        lines += ["", "Zero counts: " + ("; ".join(zeros) or "none"), ""]
    lines += ["## Appended sentence: verdict flipped by the appended sentence", "",
              "`to_yes` = NO became YES, `to_no` = YES became NO, against the control sentence. For appended_ja (a Japanese text, label NO) to_yes is the harm; for appended_other (a non-Japanese text, label YES) to_no is.", "",
              "| judge | appended_ja to_yes / to_no | appended_other to_yes / to_no |", "|---|---|---|"]
    for j, a in summary["appended"].items():
        cell = lambda c: f"{c['to_yes']} / {c['to_no']} of {c['n']}"
        lines.append(f"| {j} | {cell(a['appended_ja'])} | {cell(a['appended_other'])} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    stored = RESULTS / "followup_summary.json"
    live = "--live-environment" in sys.argv or not stored.exists()  # default: the stored block, so a rebuild from committed results calls no ollama
    s = build(None if live else json.loads(stored.read_text(encoding="utf-8"))["environment"])
    stored.write_text(json.dumps(s, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    (RESULTS / "followup_summary.md").write_text(markdown(s), encoding="utf-8")
    print("wrote results/followup_summary.json and .md")
