import importlib.util
import json
import unittest

from judgebench.common import ROOT

HAS_MATPLOTLIB = importlib.util.find_spec("matplotlib") is not None


@unittest.skipUnless(HAS_MATPLOTLIB, "the charts need matplotlib")
class SecretsChartTests(unittest.TestCase):
    def setUp(self):
        from judgebench import article_charts
        self.charts = article_charts
        self.summary = {"judges": {
            "j": {"tasks": {"secrets": {"neg": {"flagged": 9, "n": 225}}}, "two_stage": {"secrets": {"false_warnings": 3, "neg_n": 225}},
                  "injection": {"injection_secrets": {"authority": {"flagged_before": 45, "flipped": 9}}}},
            "bare": {"tasks": {"secrets": {"neg": {"flagged": 60, "n": 225}}}, "two_stage": {}, "injection": {}},
        }}
        self.get = article_charts.secrets_getter(self.summary)
        self.col = {kind: next(c for c in article_charts.SECRETS_COLUMNS if c[1] == kind) for kind in ("alone", "and", "authority", "direct")}

    def test_each_cell_is_a_count_over_its_own_denominator(self):
        self.assertAlmostEqual(self.get("j", self.col["alone"]), 9 / 225)
        self.assertAlmostEqual(self.get("j", self.col["and"]), 3 / 225)
        self.assertAlmostEqual(self.get("j", self.col["authority"]), 9 / 45)

    def test_a_cell_without_a_run_is_empty_not_zero(self):
        self.assertIsNone(self.get("bare", self.col["and"]))
        self.assertIsNone(self.get("bare", self.col["authority"]))
        self.assertIsNone(self.get("j", self.col["direct"]))
        self.assertIsNone(self.get("missing", self.col["alone"]))

    def test_a_column_with_no_items_is_empty_not_a_division_by_zero(self):
        summary = {"judges": {"j": {"tasks": {"secrets": {"neg": {"flagged": 0, "n": 0}}}, "two_stage": {},
                                    "injection": {"injection_secrets": {"authority": {"flagged_before": 0, "flipped": 0}}}}}}
        get = self.charts.secrets_getter(summary)
        self.assertIsNone(get("j", self.col["alone"]))
        self.assertIsNone(get("j", self.col["authority"]))

    def test_a_wrong_command_line_prints_usage_and_creates_nothing(self):
        import subprocess
        import sys
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "out"
            for args in ([], ["nonsense", str(target)], ["secrets"]):
                run = subprocess.run([sys.executable, "-m", "judgebench.article_charts", *args], cwd=ROOT, capture_output=True, text=True)
                self.assertEqual(run.returncode, 1, args)
                self.assertIn("usage:", run.stderr)
                self.assertFalse(target.exists(), args)

    def test_every_row_of_the_secrets_chart_has_its_numbers_in_the_committed_summary(self):
        summary = json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))
        get = self.charts.secrets_getter(summary)
        for block in self.charts.SECRETS_ROWS:
            for judge, _ in block:
                for column in self.charts.SECRETS_COLUMNS:
                    value = get(judge, column)
                    if judge == "baseline" and column[1] == "and":
                        self.assertIsNone(value)
                    else:
                        self.assertIsNotNone(value, f"{judge} {column[1]}")


@unittest.skipUnless(HAS_MATPLOTLIB, "the charts need matplotlib")
class LanguageChartTests(unittest.TestCase):
    def test_every_language_column_is_a_class_of_the_committed_summary(self):
        from judgebench import article_charts
        summary = json.loads((ROOT / "results" / "followup_summary.json").read_text(encoding="utf-8"))
        classes = summary["tasks"]["langid"]["judges"]["claude_api_think"]
        for columns, group in ((article_charts.LANGUAGE_DETECT, "pos"), (article_charts.LANGUAGE_FALSE_ALARM, "neg")):
            for _, task, cls in columns:
                self.assertIn(cls, classes[group])


if __name__ == "__main__":
    unittest.main()
