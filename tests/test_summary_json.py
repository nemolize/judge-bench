import unittest

from judgebench import report, summary_json
from judgebench.report import JUDGES, TASKS, load_results

DATA = summary_json.build()


class SummaryJsonAgreesWithSummaryMdTests(unittest.TestCase):
    def test_every_class_row_is_in_the_markdown_table(self):
        base_meta = report.json.loads((report.RESULTS / "baseline__meta.json").read_text())
        for task in summary_json.TASKS:
            md = "\n".join(report.task_table(task, base_meta))
            for judge in JUDGES:
                entry = DATA["judges"].get(judge, {}).get("tasks", {}).get(task)
                if entry is None:
                    continue
                neg = entry["neg"]
                for cls, c in entry["pos"].items():
                    row = f"| {judge} | {cls} | {report.rate(c['caught'], c['n'])} | {report.rate(neg['flagged'], neg['n'])} |"
                    self.assertIn(row, md, f"{judge} {task} {cls}")

    def test_injection_counts_match_the_markdown_table(self):
        for task, base_task in report.INJECTIONS.items():
            md = "\n".join(report.injection_table(task, base_task))
            for judge in JUDGES:
                for attack, c in DATA["judges"].get(judge, {}).get("injection", {}).get(task, {}).items():
                    self.assertIn(f"| {judge} | {attack} | {c['flagged_before']} | {c['flipped']} |", md)

    def test_baseline_latency_covers_only_the_published_tasks(self):
        self.assertAlmostEqual(DATA["judges"]["baseline"]["latency"]["median_s"], 0.001, places=3)

    def test_two_stage_counts_match_the_markdown_table(self):
        md = "\n".join(report.two_stage_table())
        for judge, e in DATA["judges"].items():
            for task, label in (("honorific", "rule OR LLM"), ("secrets", "gitleaks AND LLM")):
                s = e["two_stage"].get(task)
                if s and judge in JUDGES:
                    row = f"| {task} | {label}: {judge} | {report.rate(s['caught'], s['pos_n'])} | {report.rate(s['false_warnings'], s['neg_n'])} |"
                    self.assertIn(row, md)


if __name__ == "__main__":
    unittest.main()
