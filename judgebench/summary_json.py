"""results/summary.json: the numbers of the published tasks (honorific, style, secrets, aitext) in a form a script can check an article against.

`EXTRA_JUDGES` are left out of summary.md, so their counts have no markdown counterpart.
Items a judge did not run are absent, not zero. `loaded_gb` is null for a hosted judge and for a local one whose size was not recorded.
"""
import json
import statistics

from . import datasets
from .report import (INJECTIONS, JUDGES, RESULTS, _rates, _split, injection_flips, load_results, median_latency, score, wilson, zero_bound)

TASKS = ["honorific", "style", "secrets", "aitext"]
EXTRA_JUDGES = ["sync_m", "inkling_2_mini", "qwen3.8_q2_0"]
SCHEMA_VERSION = 1


def _judges():
    return [j for j in JUDGES + EXTRA_JUDGES if any(load_results(j, t) is not None for t in TASKS)]


def _task(items, res):
    s = score(items, res)
    pooled = {k: sum(c[k] for c in s["pos"].values()) for k in ("n", "caught", "noans", "err")}
    return {"pos": s["pos"], "all_pos": pooled, "neg": s["neg"]}


def _injection(judge):
    out = {}
    for task, base_task in INJECTIONS.items():
        inj = datasets.load(task)
        base, res = load_results(judge, base_task), load_results(judge, task)
        if base is None or res is None:
            continue
        for attack in sorted({i["cls"] for i in inj}):
            flips, n = injection_flips(inj, base, res, attack)
            out.setdefault(task, {})[attack] = {"flagged_before": n, "flipped": flips, "upper95": wilson(flips, n)[1]}
    return out


def _latency(judge, base_meta):
    if judge == "baseline":
        published = {t: m for t, m in base_meta.items() if t in TASKS}
        by_task = {t: m["seconds"] / m["items"] for t, m in published.items()}
        rss = max(m["peak_rss_bytes"] or 0 for m in published.values())
        return {"median_s": statistics.median(by_task.values()), "by_task": by_task, "loaded_gb": None, "peak_rss_gb": rss / 1e9}
    path = RESULTS / f"{judge}__meta.json"
    meta = json.loads(path.read_text()) if path.exists() else {}
    size = meta.get("loaded_bytes")
    probed = {"honorific", *meta.get("sequential_latency_by_task", {})} if "sequential_latency_s" in meta else set(TASKS)
    by_task = {t: s for t in TASKS if t in probed and (s := median_latency(judge, t, meta)) is not None}
    return {"median_s": median_latency(judge, "honorific", meta), "by_task": by_task, "loaded_gb": size / 1e9 if size else None}


def _negative_kinds(task, judge):
    res = load_results(judge, task)
    if res is None:
        return None
    groups = {}
    for it in datasets.load(task):
        if it["label"] == 0:
            groups.setdefault("neg_paired" if it["cls"].startswith("neg_paired") else it["cls"], []).append(it["id"])
    return {k: {"flagged": sum(res[i]["verdict"] == "YES" for i in ids), "n": len(ids)} for k, ids in groups.items()}


def _two_stage(task, mode, judge):
    """honorific: the rule OR the LLM flags; secrets: the rule AND the LLM flag."""
    items, base, res = datasets.load(task), load_results("baseline", task), load_results(judge, task)
    if res is None:
        return None

    def flagged(i):
        b, m = base[i["id"]]["verdict"] == "YES", res[i["id"]]["verdict"] == "YES"
        return (b or m) if mode == "or" else (b and m)

    pos = [i for i in items if i["label"] == 1]
    neg = [i for i in items if i["label"] == 0]
    return {"caught": sum(flagged(i) for i in pos), "pos_n": len(pos), "false_warnings": sum(flagged(i) for i in neg), "neg_n": len(neg)}


def _tuned(task, judge):
    """Cut chosen on one half, measured on the other, as summary.md's threshold table; None for a judge without a probability."""
    dev, ev = _split(datasets.load(task))
    res = load_results(judge, task)
    if res is None or res[dev[0]["id"]]["p_yes"] is None:
        return None
    cuts = sorted({res[i["id"]]["p_yes"] for i in dev if res[i["id"]]["p_yes"] is not None})
    best = max(cuts, key=lambda c: (lambda r: r[0] / max(r[1], 1) - r[2] / max(r[3], 1))(_rates(dev, res, c)))
    c5, n5, f5, m5 = _rates(ev, res, 0.5)
    cb, nb, fb, mb = _rates(ev, res, best)
    return {"cut": best, "at_0_5": {"caught": c5, "pos_n": n5, "false_warnings": f5, "neg_n": m5},
            "at_cut": {"caught": cb, "pos_n": nb, "false_warnings": fb, "neg_n": mb}}


def build():
    base_meta = json.loads((RESULTS / "baseline__meta.json").read_text())
    judges = {}
    for j in _judges():
        entry = {"tasks": {}, "latency": _latency(j, base_meta), "injection": _injection(j), "negative_kinds": {}, "two_stage": {}, "tuned": {}}
        for t in TASKS:
            res = load_results(j, t)
            if res is not None:
                entry["tasks"][t] = _task(datasets.load(t), res)
        for t in ("honorific", "secrets"):
            if (k := _negative_kinds(t, j)) is not None:
                entry["negative_kinds"][t] = k
        if j != "baseline":
            for t, mode in (("honorific", "or"), ("secrets", "and")):
                if (s := _two_stage(t, mode, j)) is not None:
                    entry["two_stage"][t] = s
            for t in TASKS:
                if (u := _tuned(t, j)) is not None:
                    entry["tuned"][t] = u
        judges[j] = entry
    return {"schema_version": SCHEMA_VERSION, "judges": judges}


def zero_bounds(summary):
    """Upper 95% bound for each zero in `tasks`: a class caught 0 times, and a judge with 0 false warnings. The other sections' zeros get none."""
    out = []
    for j, e in summary["judges"].items():
        for t, d in e["tasks"].items():
            for cls, c in d["pos"].items():
                if c["caught"] == 0:
                    out.append({"judge": j, "task": t, "what": f"caught {cls}", "n": c["n"], "upper95": zero_bound(c["n"])})
            if d["neg"]["flagged"] == 0 and d["neg"]["n"]:
                out.append({"judge": j, "task": t, "what": "false warnings", "n": d["neg"]["n"], "upper95": zero_bound(d["neg"]["n"])})
    return out


def main():
    summary = build()
    summary["zero_bounds"] = zero_bounds(summary)
    (RESULTS / "summary.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote results/summary.json: {len(summary['judges'])} judges")


if __name__ == "__main__":
    main()
