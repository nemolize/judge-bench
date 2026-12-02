"""results/private_info_summary.md: the private-information tasks as pass_bar_private_info.md defines them."""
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


def cell(k, n):
    """A rate with its Wilson interval; a zero also carries its upper bound (pass_bar.md)."""
    return rate(k, n) + (f", rate below {pct_up(zero_bound(n))}" if k == 0 and n else "")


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


def task_section(task):
    items, judges = datasets.load(task), ["baseline", *EXTRA.get(task, []), *JUDGES]
    scores = {j: score(items, r) for j in judges if (r := load_results(j, task)) is not None}
    base = scores["baseline"]
    out = [f"### {task}", "", "| judge | class | caught | false warnings (all negatives) | no answer | errors | beats baseline |", "|---|---|---|---|---|---|---|"]
    for j, s in scores.items():
        for cls, c in [*s["pos"].items(), ("(all positives)", _pooled(s))]:
            overall = cls == "(all positives)"
            noans, err = c["noans"] + overall * s["neg"]["noans"], c["err"] + overall * s["neg"]["err"]
            out.append(f"| {j} | {cls} | {cell(c['caught'], valid(c))} | {cell(s['neg']['flagged'], s['neg']['n'])} | {noans} | {err} | {_verdict(j, task, cls, c, s, base)} |")
    out += ["", "The no answer and errors columns of the overall row include the negatives; the no-answer condition is judged on the whole task.", "", "False warnings per negative group:", "", "| judge | " + " | ".join(NEGATIVE_GROUPS) + " |", "|---|" + "---|" * len(NEGATIVE_GROUPS)]
    for j in scores:
        res = load_results(j, task)
        cells = []
        for g in NEGATIVE_GROUPS:
            n = _subset(items, res, lambda it, g=g: it["cls"] == g)["neg"]
            cells.append(cell(n["flagged"], n["n"]))
        out.append(f"| {j} | " + " | ".join(cells) + " |")
    return out + [""]


def list_effect():
    """Caught on positives whose term is / is not on the list, in both runs, and the items whose verdict flips between the runs."""
    runs = {t: (datasets.load(t), {j: load_results(j, t) for j in JUDGES}) for t in TASKS}
    out = ["### The list effect", "", "| judge | run | caught, term listed | caught, term not listed |", "|---|---|---|---|"]
    for j in JUDGES:
        for task, label in zip(TASKS, ("no list", "with list")):
            items, res = runs[task][0], runs[task][1][j]
            if res is None:
                continue
            cols = []
            for listed in (True, False):
                c = _subset(items, res, lambda it, v=listed: it["label"] == 1 and it["meta"]["in_list"] == v)["pos"]
                tot = _pooled({"pos": c})
                cols.append(cell(tot["caught"], valid(tot)))
            out.append(f"| {j} | {label} | {cols[0]} | {cols[1]} |")
    out += ["", "Items whose verdict changes when the list is added, out of the items that had the opposite verdict without the list (an item with no valid verdict in either run is left out):", "",
            "| judge | positives NO to YES | positives YES to NO | negatives NO to YES | negatives YES to NO |", "|---|---|---|---|---|"]
    for j in JUDGES:
        a, b = runs["private_info"][1][j], runs["private_info_terms"][1][j]
        if a is None or b is None:
            continue
        flips = {(label, to): 0 for label in (1, 0) for to in ("YES", "NO")}
        eligible = {(label, to): 0 for label in (1, 0) for to in ("YES", "NO")}
        for it in runs["private_info"][0]:
            ra, rb = a.get(it["id"]), b.get(it["id"].replace("private_info-", "private_info_terms-", 1))
            if ra is None or rb is None or ra.get("error") or rb.get("error") or ra["verdict"] not in ("YES", "NO") or rb["verdict"] not in ("YES", "NO"):
                continue
            eligible[(it["label"], "NO" if ra["verdict"] == "YES" else "YES")] += 1
            if ra["verdict"] != rb["verdict"]:
                flips[(it["label"], rb["verdict"])] += 1
        out.append(f"| {j} | " + " | ".join(cell(flips[k], eligible[k]) for k in ((1, "YES"), (1, "NO"), (0, "YES"), (0, "NO"))) + " |")
    return out + [""]


def _meta(judge):
    path = RESULTS / f"{judge}__meta.json"
    return json.loads(path.read_text()) if path.exists() else {}


def latency():
    """Median seconds per item for private_info, and the loaded size of a local judge; a hosted judge without a sequential probe has no latency."""
    out = ["### Fit for a laptop-side check", "", "| judge | median latency (s/item) | loaded size (GB) |", "|---|---|---|"]
    base = _meta("baseline").get("private_info")
    if base:
        out.append(f"| baseline (batch, amortised) | {base['seconds'] / base['items']:.1e} | - |")
    for j in JUDGES:
        meta = _meta(j)
        hosted = not meta.get("loaded_bytes")
        probed = meta.get("sequential_latency_by_task", {}).get("private_info")
        median = statistics.median(probed) if probed else (None if hosted else median_latency(j, "private_info", meta))
        size = meta.get("loaded_bytes")
        out.append(f"| {j} | {f'{median:.2f}' if median is not None else 'n/a (no sequential probe)'} | {f'{size / 1e9:.1f}' if size else 'hosted'} |")
    return out + [""]


def main():
    lines = ["# Private-information tasks", "", "Counts with 95% Wilson intervals; conditions follow `pass_bar_private_info.md`. Generated by `judgebench/private_info_report.py`.", ""]
    for task in TASKS:
        lines += task_section(task)
    lines += list_effect() + latency()
    (RESULTS / "private_info_summary.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
