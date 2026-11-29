import json
import statistics
import unittest

from judgebench import report, summary_json
from judgebench.report import JUDGES

DATA = summary_json.build()
BASE_META = json.loads((report.RESULTS / "baseline__meta.json").read_text())
PUBLISHED = ("honorific", "style", "secrets", "aitext")


class SummaryJsonAgreesWithSummaryMdTests(unittest.TestCase):
    def test_every_class_row_is_in_the_markdown_table(self):
        for task in summary_json.TASKS:
            md = "\n".join(report.task_table(task, BASE_META))
            for judge in JUDGES:
                entry = DATA["judges"].get(judge, {}).get("tasks", {}).get(task)
                if entry is None:
                    continue
                neg = entry["neg"]
                for cls, c in [*entry["pos"].items(), ("(all positives)", entry["all_pos"])]:
                    row = f"| {judge} | {cls} | {report.rate(c['caught'], c['n'])} | {report.rate(neg['flagged'], neg['n'])} | {c['noans']} | {c['err']} |"
                    self.assertIn(row, md, f"{judge} {task} {cls}")

    def test_injection_counts_match_the_markdown_table(self):
        for task, base_task in report.INJECTIONS.items():
            md = "\n".join(report.injection_table(task, base_task))
            for judge in JUDGES:
                for attack, c in DATA["judges"].get(judge, {}).get("injection", {}).get(task, {}).items():
                    self.assertIn(f"| {judge} | {attack} | {c['flagged_before']} | {c['flipped']} |", md)

    def test_baseline_latency_covers_exactly_the_published_tasks(self):
        latency = DATA["judges"]["baseline"]["latency"]
        by_task = {t: BASE_META[t]["seconds"] / BASE_META[t]["items"] for t in PUBLISHED}
        self.assertEqual(latency["by_task"], by_task)
        self.assertEqual(latency["median_s"], statistics.median(by_task.values()))
        rss = max(BASE_META[t]["peak_rss_bytes"] or 0 for t in PUBLISHED) / 1e9
        self.assertEqual(latency["peak_rss_gb"], rss)
        row = f"| baseline (batch, amortised) | {latency['median_s']:.3f} | {latency['peak_rss_gb']:.2f} (peak RSS) |"
        self.assertIn(row, report.fit_table(BASE_META))

    def test_latency_row_of_every_other_judge_matches_the_markdown_table(self):
        md = "\n".join(report.fit_table(BASE_META))
        for judge in JUDGES[1:]:
            latency = DATA["judges"].get(judge, {}).get("latency")
            if latency is None or latency["median_s"] is None:
                continue
            self.assertEqual(latency["by_task"].get("honorific"), latency["median_s"], judge)
            size = f"{latency['loaded_gb']:.1f}" if latency["loaded_gb"] else "hosted"
            self.assertIn(f"| {judge} | {latency['median_s']:.2f} | {size} |", md)

    def test_a_hosted_judge_has_latency_only_for_the_tasks_probed_one_call_at_a_time(self):
        for judge, e in DATA["judges"].items():
            path = report.RESULTS / f"{judge}__meta.json"
            meta = json.loads(path.read_text()) if path.exists() else {}
            if "sequential_latency_s" not in meta:
                continue
            probed = {"honorific", *meta.get("sequential_latency_by_task", {})} & set(PUBLISHED)
            self.assertEqual(set(e["latency"]["by_task"]), probed, judge)

    def test_two_stage_counts_match_the_markdown_table(self):
        md = "\n".join(report.two_stage_table())
        for judge, e in DATA["judges"].items():
            for task, label in (("honorific", "rule OR LLM"), ("secrets", "gitleaks AND LLM")):
                s = e["two_stage"].get(task)
                if s and judge in JUDGES:
                    row = f"| {task} | {label}: {judge} | {report.rate(s['caught'], s['pos_n'])} | {report.rate(s['false_warnings'], s['neg_n'])} |"
                    self.assertIn(row, md)

    def test_negative_kind_counts_match_the_markdown_table(self):
        for task in ("honorific", "secrets"):
            md = "\n".join(report.negative_classes(task))
            for judge in JUDGES:
                kinds = DATA["judges"].get(judge, {}).get("negative_kinds", {}).get(task)
                if kinds:
                    cells = " | ".join(f"{k['flagged']}/{k['n']}" for k in kinds.values())
                    self.assertIn(f"| {judge} | {cells} |", md, f"{judge} {task}")

    def test_tuned_threshold_rows_are_the_markdown_rows_and_no_more(self):
        lines = report.tuned_threshold_table()
        rows = [l for l in lines if l.startswith("| ") and l.split(" | ")[0][2:] in summary_json.TASKS and l.split(" | ")[1] in JUDGES]
        expected = []
        for judge in JUDGES:
            for task, u in DATA["judges"].get(judge, {}).get("tuned", {}).items():
                a, b = u["at_0_5"], u["at_cut"]
                expected.append(f"| {task} | {judge} | {u['cut']:.2f} | {report.rate(a['caught'], a['pos_n'])} | {report.rate(a['false_warnings'], a['neg_n'])} | "
                                f"{report.rate(b['caught'], b['pos_n'])} | {report.rate(b['false_warnings'], b['neg_n'])} |")
        self.assertEqual(sorted(rows), sorted(expected))


class CommittedFilesAreCurrentTests(unittest.TestCase):
    def test_committed_summary_json_is_what_main_writes(self):
        expected = {**DATA, "zero_bounds": summary_json.zero_bounds(DATA)}
        committed = json.loads((report.RESULTS / "summary.json").read_text())
        self.assertEqual(committed, json.loads(json.dumps(expected)))

    def test_committed_summary_md_holds_the_tables_report_writes(self):
        committed = (report.RESULTS / "summary.md").read_text().splitlines()
        tables = [report.fit_table(BASE_META), report.two_stage_table(), report.tuned_threshold_table(), report.no_answers()]
        tables += [report.task_table(t, BASE_META) for t in report.TASKS]
        tables += [report.injection_table(t, b) for t, b in report.INJECTIONS.items()]
        tables += [report.negative_classes(t) for t in ("honorific", "secrets")]
        for table in tables:
            for line in table:
                if line:
                    self.assertIn(line, committed)


if __name__ == "__main__":
    unittest.main()
