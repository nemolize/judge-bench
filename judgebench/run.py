"""CLI: build datasets, run baselines and judges, write per-item results.

  python -m judgebench.run build
  python -m judgebench.run baseline
  python -m judgebench.run judge <ollama-model | <ollama-model>+think | claude_haiku | claude_api_think | claude_api_off | gemini_flash | gemini_3_8_flash | gemini_4_hydrogen> [task ...]
"""
import datetime
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor

from . import baselines, datasets, judges
from .common import ROOT, read_jsonl, write_jsonl

RESULTS = ROOT / "results"
CLAUDE_WORKERS = 6
LATENCY_PROBE = 20


def run_baseline(tasks=None):
    """Baselines for the named tasks (all when none); the stored meta of the other tasks is kept."""
    meta_path = RESULTS / "baseline__meta.json"
    meta = json.loads(meta_path.read_text()) if meta_path.exists() else {}
    for task in tasks or datasets.TASKS:
        items = datasets.load(task)
        flagged, stats = baselines.run(task, items)
        rows = [{"id": it["id"], "verdict": "YES" if flagged[it["id"]] else "NO", "p_yes": None} for it in items]
        write_jsonl(RESULTS / f"baseline__{task}.jsonl", rows)
        meta[task] = {**stats, "items": len(items)}
    meta_path.write_text(json.dumps(meta, indent=2))


def run_fasttext(model_path):
    """The langid fastText baseline, written as its own judge `fasttext` (pip install fasttext-numpy2-wheel; model file path given)."""
    items = datasets.load("langid")
    flagged, stats = baselines.fasttext_not_japanese(items, model_path)
    write_jsonl(RESULTS / "fasttext__langid.jsonl", [{"id": it["id"], "verdict": "YES" if flagged[it["id"]] else "NO", "p_yes": None} for it in items])
    (RESULTS / "fasttext__meta.json").write_text(json.dumps({"langid": {**stats, "items": len(items)}}, indent=2))


def run_gitleaks(task):
    """gitleaks over a non-secrets task, written as its own judge `gitleaks` (the baseline file of the task stays the rule baseline)."""
    items = datasets.load(task)
    flagged, stats = baselines.gitleaks(items)
    write_jsonl(RESULTS / f"gitleaks__{task}.jsonl", [{"id": it["id"], "verdict": "YES" if flagged[it["id"]] else "NO", "p_yes": None} for it in items])
    meta_path = RESULTS / "gitleaks__meta.json"
    meta = json.loads(meta_path.read_text()) if meta_path.exists() else {}
    meta[task] = {**stats, "items": len(items)}
    meta_path.write_text(json.dumps(meta, indent=2))


def _one(judge, task, it):
    try:
        today = datetime.date.today().isoformat()
        if getattr(judge, "decisions", False):
            return {"id": it["id"], **judge.decide(datasets.PROMPT_TASK.get(task, task), it["text"]), "measured_at": today}
        return {"id": it["id"], **judge.ask(datasets.prompt_for(task, it["text"])), "measured_at": today}
    except Exception as exc:
        return {"id": it["id"], "verdict": None, "p_yes": None, "latency_s": None, "error": str(exc)[:300]}


def preflight(judge, task):
    """One call before the task loop: an unreachable judge stops the run instead of writing a file of error rows."""
    first = next(iter(datasets.load(task)), None)
    if first is not None:
        res = _one(judge, task, first)
        if res.get("error"):
            raise RuntimeError(f"{judge.name} is unreachable, nothing was written: {res['error']}")


def run_judge(name, tasks):
    judge = judges.make(name)
    if tasks:
        preflight(judge, tasks[0])
    meta_path = RESULTS / f"{judge.name}__meta.json"
    meta = json.loads(meta_path.read_text()) if meta_path.exists() else {}
    for task in tasks:
        out = RESULTS / f"{judge.name}__{task}.jsonl"
        stored = read_jsonl(out) if out.exists() else []
        only = os.environ.get("JUDGEBENCH_ONLY_CLS")  # comma-separated classes: a slow judge runs just those (the report skips unrun rows)
        items = datasets.load(task)
        selected = {it["id"] for it in items if not only or it["cls"] in only.split(",")}
        done = {r["id"]: r for r in stored if not r.get("error")}
        outside = [r for r in stored if r.get("error") and r["id"] not in selected]  # a filtered rerun must not drop other classes' rows
        todo = [it for it in items if it["id"] not in done and it["id"] in selected]
        if getattr(judge, "hosted", False):
            with ThreadPoolExecutor(max_workers=CLAUDE_WORKERS) as pool:
                new = list(pool.map(lambda it: _one(judge, task, it), todo))
        else:
            new = [_one(judge, task, it) for it in todo]
            loaded = judge.loaded_bytes()
            if loaded is not None and ("honorific" in tasks or "loaded_bytes" not in meta):
                meta["loaded_bytes"] = loaded
        write_jsonl(out, list(done.values()) + outside + new)
        print(task, len(new), "new,", sum(1 for r in new if r.get("error")), "errors", flush=True)
    meta_path.write_text(json.dumps(meta, indent=2))


def rederive(name):
    """Recompute verdicts of stored Ollama results from their probability (no model call)."""
    for path in RESULTS.glob(f"{name}__*.jsonl"):
        rows = read_jsonl(path)
        for r in rows:
            if r.get("p_yes") is not None and not r.get("error"):
                r["verdict"] = "YES" if r["p_yes"] >= 0.5 else "NO"
        write_jsonl(path, rows)


def run_latency_probe(name, task="honorific"):
    """Hosted judges run in parallel, so per-item latency is probed one call at a time."""
    judge = judges.make(name)
    items = datasets.load(task)[:LATENCY_PROBE]
    times = [t for t in (_one(judge, task, it)["latency_s"] for it in items) if t is not None]
    if not times:
        print(f"no probe call succeeded for {judge.name} on {task}; the stored latency is left as it was", flush=True)
        return
    meta_path = RESULTS / f"{judge.name}__meta.json"
    meta = json.loads(meta_path.read_text()) if meta_path.exists() else {}
    meta.setdefault("sequential_latency_by_task", {})[task] = times
    if task == "honorific":
        meta["sequential_latency_s"] = times
    meta_path.write_text(json.dumps(meta, indent=2))


def probe_tasks(asked):
    """The tasks whose sequential latency a hosted run re-probes: those asked, or both when none was named."""
    return [t for t in ("honorific", "private_setup", "private_info") if not asked or t in asked]


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "build":
        print(json.dumps(datasets.manifest(), indent=2))
    elif cmd == "baseline":
        run_baseline(sys.argv[2:])
    elif cmd == "fasttext":
        run_fasttext(sys.argv[2])
    elif cmd == "gitleaks":
        run_gitleaks(sys.argv[2])
    elif cmd == "rederive":
        rederive(sys.argv[2])
    elif cmd == "judge":
        run_judge(sys.argv[2], sys.argv[3:] or list(datasets.TASKS))
        if getattr(judges.make(sys.argv[2]), "hosted", False):
            for probe_task in probe_tasks(sys.argv[3:]):
                run_latency_probe(sys.argv[2], probe_task)
