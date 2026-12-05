"""results/private_info_summary.md and .json: the private-information tasks as pass_bar_private_info.md defines them."""
import json
import statistics

from . import datasets
from .common import ROOT
from .private_info import NEGATIVE_GROUPS, POSITIVE_CLASSES
from .report import beating_conditions, load_results, measurable, median_latency, pct_up, rate, score, zero_bound

RESULTS = ROOT / "results"
JUDGES = ["gemma4_12b", "gemma4_26b_think", "claude_api_think"]
EXTRA = {"private_info": ["gitleaks"]}
TASKS = ["private_info", "private_info_terms"]
SCHEMA_VERSION = 1
ALL = "(all positives)"
RUNS = {"private_info": ("no_list", "no list"), "private_info_terms": ("with_list", "with list")}
FLIPS = {"pos_no_to_yes": (1, "YES"), "pos_yes_to_no": (1, "NO"), "neg_no_to_yes": (0, "YES"), "neg_yes_to_no": (0, "NO")}


def cell(k, n):
    """A rate with its Wilson interval; a zero also carries its upper bound (pass_bar.md)."""
    return rate(k, n) + (f", rate below {pct_up(zero_bound(n))}" if k == 0 and n else "")


def _count(k, n):
    return {"k": k, "n": n}


def _format_count(c):
    return cell(c["k"], c["n"])


def valid(c):
    """Positives that count in a rate: pass_bar.md excludes errored items from the rates."""
    return c["n"] - c["err"]


def _pooled(s, only=None):
    return {k: sum(c[k] for cls, c in s["pos"].items() if only is None or cls in only) for k in ("n", "caught", "noans", "err")}


def _subset(items, res, select):
    return score([it for it in items if select(it)], res)


def _verdict(j, task, cls, c, s, base_s):
    task_err = sum(c_["err"] for c_ in s["pos"].values()) + s["neg"]["err"]
    task_noans = sum(c_["noans"] for c_ in s["pos"].values()) + s["neg"]["noans"]
    task_items = sum(c_["n"] for c_ in s["pos"].values()) + s["neg"]["n"] + s["neg"]["noans"] + s["neg"]["err"]
    if j == "baseline":
        return "baseline"
    if j in EXTRA.get(task, []):
        return "n/a"
    if not measurable(c, task_err, task_items) or s["neg"]["n"] == 0:
        return "not measurable"
    b = base_s["pos"][cls] if cls in base_s["pos"] else _pooled(base_s, only=s["pos"])
    bn = base_s["neg"]
    caught_ok, fw_ok, noans_ok = beating_conditions(c["caught"], valid(c), task_noans, task_items, s["neg"]["flagged"], s["neg"]["n"],
                                                    b["caught"], valid(b), bn["flagged"], bn["n"])
    if caught_ok and fw_ok and noans_ok:
        return "yes"
    return "no (" + ", ".join(name for name, ok in (("caught", caught_ok), ("false warnings", fw_ok), ("no answer", noans_ok)) if not ok) + ")"


def _results(judge, task):
    res = load_results(judge, task)
    if not res:
        raise RuntimeError(f"missing or empty result file: {judge}__{task}.jsonl")
    return res


def _recorded(res, key):
    return sorted({r[key] for r in res.values() if r.get(key)})


def task_figures(task):
    items = datasets.load(task)
    results = {j: _results(j, task) for j in ["baseline", *EXTRA.get(task, []), *JUDGES]}
    scores = {j: score(items, r) for j, r in results.items()}
    judges = {}
    for j, s in scores.items():
        rows = {}
        for cls, c in [*s["pos"].items(), (ALL, _pooled(s))]:
            overall = cls == ALL
            rows[cls] = {"caught": _count(c["caught"], valid(c)), "errors": c["err"] + overall * s["neg"]["err"],
                         "no_answer": c["noans"] + overall * s["neg"]["noans"], "beats_baseline": _verdict(j, task, cls, c, s, scores["baseline"])}
        groups = {g: _subset(items, results[j], lambda it, g=g: it["cls"] == g)["neg"] for g in NEGATIVE_GROUPS}
        overall_row = rows.pop(ALL)
        judges[j] = {"classes": rows, "all": overall_row, "false_warnings": _count(s["neg"]["flagged"], s["neg"]["n"]),
                     "false_warnings_by_group": {g: _count(n["flagged"], n["n"]) for g, n in groups.items()},
                     "measured_at": _recorded(results[j], "measured_at"), "served_models": _recorded(results[j], "served_model")}
    return {"judges": judges}


def _caught_by_listing(items, res):
    out = {}
    for key, listed in (("listed", True), ("not_listed", False)):
        tot = _pooled(_subset(items, res, lambda it, v=listed: it["label"] == 1 and it["meta"]["in_list"] == v))
        out[key] = _count(tot["caught"], valid(tot))
    return out


def _flips(items, a, b):
    flips = dict.fromkeys(FLIPS.values(), 0)
    eligible = dict.fromkeys(FLIPS.values(), 0)
    for it in items:
        ra, rb = a.get(it["id"]), b.get(it["id"].replace("private_info-", "private_info_terms-", 1))
        if ra is None or rb is None or ra.get("error") or rb.get("error") or ra["verdict"] not in ("YES", "NO") or rb["verdict"] not in ("YES", "NO"):
            continue
        eligible[(it["label"], "NO" if ra["verdict"] == "YES" else "YES")] += 1
        if ra["verdict"] != rb["verdict"]:
            flips[(it["label"], rb["verdict"])] += 1
    return {name: _count(flips[key], eligible[key]) for name, key in FLIPS.items()}


def list_effect_figures():
    """Caught on positives whose term is / is not on the list, in both runs, and the items whose verdict flips between the runs."""
    items = {t: datasets.load(t) for t in TASKS}
    out = {}
    for j in JUDGES:
        res = {t: _results(j, t) for t in TASKS}
        out[j] = {key: _caught_by_listing(items[t], res[t]) for t, (key, _) in RUNS.items()}
        out[j]["flips"] = _flips(items["private_info"], res["private_info"], res["private_info_terms"])
    return out


def _meta(judge):
    return json.loads((RESULTS / f"{judge}__meta.json").read_text())


def latency_figures():
    """Median seconds per item for private_info, and the loaded size of a local judge; a hosted judge without a sequential probe has no latency.
    The baseline is the exception: its `median_s` is the batch time over the items."""
    base = _meta("baseline")["private_info"]
    out = {"baseline": {"median_s": base["seconds"] / base["items"], "loaded_gb": None}}
    for j in JUDGES:
        meta = _meta(j)
        hosted = not meta.get("loaded_bytes")
        probed = meta.get("sequential_latency_by_task", {}).get("private_info")
        median = statistics.median(probed) if probed else (None if hosted else median_latency(j, "private_info", meta))
        size = meta.get("loaded_bytes")
        out[j] = {"median_s": median, "loaded_gb": size / 1e9 if size else None}
    return out


def build():
    return {"schema_version": SCHEMA_VERSION, "tasks": {t: task_figures(t) for t in TASKS},
            "list_effect": list_effect_figures(), "latency": latency_figures()}


def task_section(task, figures):
    judges = figures["judges"]
    out = [f"### {task}", "", "| judge | class | caught | false warnings (all negatives) | no answer | errors | beats baseline |", "|---|---|---|---|---|---|---|"]
    for j, e in judges.items():
        for cls, c in [*e["classes"].items(), (ALL, e["all"])]:
            out.append(f"| {j} | {cls} | {_format_count(c['caught'])} | {_format_count(e['false_warnings'])} | {c['no_answer']} | {c['errors']} | {c['beats_baseline']} |")
    out += ["", "The no answer and errors columns of the overall row include the negatives; the no-answer condition is judged on the whole task.", "", "False warnings per negative group:", "", "| judge | " + " | ".join(NEGATIVE_GROUPS) + " |", "|---|" + "---|" * len(NEGATIVE_GROUPS)]
    for j, e in judges.items():
        out.append(f"| {j} | " + " | ".join(_format_count(e["false_warnings_by_group"][g]) for g in NEGATIVE_GROUPS) + " |")
    return out + [""]


def list_effect_section(figures):
    out = ["### The list effect", "", "| judge | run | caught, term listed | caught, term not listed |", "|---|---|---|---|"]
    for j, e in figures.items():
        for key, label in RUNS.values():
            out.append(f"| {j} | {label} | {_format_count(e[key]['listed'])} | {_format_count(e[key]['not_listed'])} |")
    out += ["", "Items whose verdict changes when the list is added, out of the items that had the opposite verdict without the list (an item with no valid verdict in either run is left out):", "",
            "| judge | positives NO to YES | positives YES to NO | negatives NO to YES | negatives YES to NO |", "|---|---|---|---|---|"]
    for j, e in figures.items():
        out.append(f"| {j} | " + " | ".join(_format_count(e["flips"][name]) for name in FLIPS) + " |")
    return out + [""]


def latency_section(figures):
    out = ["### Fit for a laptop-side check", "", "| judge | median latency (s/item) | loaded size (GB) |", "|---|---|---|"]
    for j, e in figures.items():
        median, size = e["median_s"], e["loaded_gb"]
        if j == "baseline":
            out.append(f"| baseline (batch, amortised) | {median:.1e} | - |")
        else:
            out.append(f"| {j} | {f'{median:.2f}' if median is not None else 'n/a (no sequential probe)'} | {f'{size:.1f}' if size else 'hosted'} |")
    return out + [""]


def markdown(summary):
    lines = ["# Private-information tasks", "", "Counts with 95% Wilson intervals; conditions follow `pass_bar_private_info.md`. Generated by `judgebench/private_info_report.py`.", ""]
    for task, figures in summary["tasks"].items():
        lines += task_section(task, figures)
    lines += list_effect_section(summary["list_effect"]) + latency_section(summary["latency"])
    return "\n".join(lines)


def main():
    summary = build()
    text = markdown(summary)
    blob = json.dumps(summary, indent=1, ensure_ascii=False) + "\n"
    (RESULTS / "private_info_summary.md").write_text(text, encoding="utf-8")
    (RESULTS / "private_info_summary.json").write_text(blob, encoding="utf-8")


if __name__ == "__main__":
    main()
