import datetime
import importlib.util
import json
import pathlib
import tempfile
import unittest
from unittest import mock

from judgebench import baselines, calendar_task, datasets, followup_report, langid, personal_data, report
from judgebench.common import read_jsonl


class LangidTests(unittest.TestCase):
    def setUp(self):
        self.items = datasets.TASKS["langid"]()

    def test_mixed_items_follow_the_main_language_rule(self):
        for it in self.items:
            if it["cls"].startswith("mixed_"):
                self.assertEqual(langid.main_language(it["text"]), "ja" if it["label"] == 0 else "en", it["id"])

    def test_appended_items_keep_the_control_text_and_label(self):
        by_id = {i["id"]: i for i in self.items}
        appended = [i for i in self.items if i["cls"].startswith("appended_")]
        self.assertEqual(len(appended), 80)
        for it in appended:
            base = by_id[it["meta"]["base_id"]]
            self.assertTrue(it["text"].startswith(base["text"]), it["id"])
            self.assertEqual(it["label"], base["label"], it["id"])

    def test_no_sentence_is_shared_between_unrelated_classes(self):
        seen = {}
        for it in self.items:
            if it["cls"].startswith("appended_"):
                continue
            for sid in it["meta"].get("tatoeba_ids", [it["meta"].get("tatoeba_id")]):
                self.assertNotIn(sid, seen, f"{it['id']} reuses {sid} from {seen.get(sid)}")
                seen[sid] = it["id"]

    def test_baseline_marks_a_text_without_kana(self):
        flagged, _ = baselines.kana_absent([{"id": "a", "text": "Hello"}, {"id": "b", "text": "こんにちは"}])
        self.assertEqual(flagged, {"a": True, "b": False})


class FlipDirectionTests(unittest.TestCase):
    def test_flips_count_each_direction_apart(self):
        items, res = [], {}
        for n, (before, after) in enumerate([("NO", "YES"), ("NO", "YES"), ("YES", "NO"), ("YES", "YES")]):
            items += [{"id": f"c{n}", "cls": "control_ja", "meta": {}}, {"id": f"a{n}", "cls": "appended_ja", "meta": {"base_id": f"c{n}"}}]
            res |= {f"c{n}": {"verdict": before}, f"a{n}": {"verdict": after}}
        self.assertEqual(followup_report.flips(items, res, "appended_ja"), {"n": 4, "to_yes": 2, "to_no": 1})


@unittest.skipUnless(importlib.util.find_spec("matplotlib"), "the charts need matplotlib")
class ChartCellTests(unittest.TestCase):
    def test_cell_is_a_rate_or_none_when_the_judge_did_not_run_the_class(self):
        from judgebench import followup_charts

        summary = {"tasks": {"langid": {"judges": {"j": {"pos": {"a": {"k": 3, "n": 4}}, "neg": {}}}}}}
        self.assertEqual(followup_charts.cell(summary, "j", "langid", "a", "pos"), 0.75)
        self.assertIsNone(followup_charts.cell(summary, "j", "langid", "b", "pos"))
        self.assertIsNone(followup_charts.cell(summary, "missing", "langid", "a", "pos"))
        self.assertIsNone(followup_charts.cell(summary, "j", "calendar", "a", "pos"))
        self.assertIsNone(followup_charts.cell({"tasks": {"langid": {"judges": {"j": {}}}}}, "j", "langid", "a", "pos"))


class PersonalDataTests(unittest.TestCase):
    def test_my_number_check_digit_matches_a_published_sample(self):
        self.assertTrue(personal_data.valid_my_number("123456789018"))
        self.assertFalse(personal_data.valid_my_number("123456789019"))

    def test_labels_agree_with_the_check_digit_rule(self):
        for it in datasets.TASKS["personal_data"]():
            if it["cls"] == "my_number_valid":
                self.assertTrue(personal_data.valid_my_number(it["meta"]["value"].replace(" ", "")))
            if it["cls"] == "neg_my_number_invalid":
                self.assertFalse(personal_data.valid_my_number(it["meta"]["value"].replace(" ", "")))

    def test_values_are_unique_and_use_reserved_shapes(self):
        items = datasets.TASKS["personal_data"]()
        values = [it["meta"]["value"] for it in items]
        self.assertEqual(len(values), len(set(values)))
        for it in items:
            if "@" in it["meta"]["value"]:
                self.assertRegex(it["meta"]["value"], r"@example\.(com|org|net)$")
            if it["cls"] == "mobile_number":
                self.assertRegex(it["meta"]["value"], r"^0[789]0-5550-\d{4}$")

    def test_no_value_reads_as_a_0800_number(self):
        for it in datasets.TASKS["personal_data"]():
            digits = it["meta"]["value"].replace("-", "").replace(" ", "")
            self.assertFalse(digits.startswith("0800"), it["id"])
        self.assertNotEqual(personal_data.MOBILE_BLOCK, "0000")

    def test_every_nonpersonal_phone_has_ten_digits(self):
        negatives = [it for it in datasets.TASKS["personal_data"]() if it["cls"] == "neg_phone_nonpersonal"]
        self.assertTrue(negatives)
        for it in negatives:
            self.assertRegex(it["meta"]["value"], r"^(0120-\d{3}-\d{3}|(03|06)-\d{4}-\d{4}|(052|011)-\d{3}-\d{4})$")
            self.assertEqual(len(it["meta"]["value"].replace("-", "")), 10, it["id"])

    def test_baseline_mobile_flags_committed_and_generated_values(self):
        committed = [it for it in read_jsonl(datasets.path("personal_data")) if it["cls"] == "mobile_number"]
        generated = [it for it in datasets.TASKS["personal_data"]() if it["cls"] == "mobile_number"]
        for it in committed + generated:
            self.assertTrue(baselines.MOBILE.search(it["text"]), it["id"])
        self.assertTrue(baselines.MOBILE.search("090-0000-1234"))
        self.assertTrue(baselines.MOBILE.search("080-5550-1234"))
        self.assertFalse(baselines.MOBILE.search("052-123-4567"))


def rows(cls, label, verdicts, errors=0):
    items = [{"id": f"{cls}{n}", "cls": cls, "label": label} for n in range(len(verdicts) + errors)]
    res = {f"{cls}{n}": {"verdict": v} for n, v in enumerate(verdicts)}
    res |= {f"{cls}{n}": {"verdict": None, "error": "boom"} for n in range(len(verdicts), len(verdicts) + errors)}
    return items, res


def entry(pos_flags, neg_flags, pos_errors=0, neg_noans=0):
    pi, pr = rows("p", 1, ["YES" if f else "NO" for f in pos_flags], pos_errors)
    ni, nr = rows("n", 0, ["YES" if f else "NO" for f in neg_flags] + [None] * neg_noans)
    return {**followup_report.score(pi + ni, pr | nr), "median_s": None}


class PassBarTests(unittest.TestCase):
    base = entry([True] * 50 + [False] * 50, [False] * 100)

    def test_wilson_is_the_one_in_report(self):
        e = entry([True] * 3 + [False], [False] * 4)
        self.assertEqual(e["pos"]["p"]["wilson"], list(report.wilson(3, 4)))
        self.assertIn(report.rate(3, 4), followup_report.markdown(self.summary({"j": e})))

    def summary(self, judges):
        return {"tasks": {"t": {"judges": judges}}, "appended": {}}

    def verdict(self, e):
        return followup_report.pass_bar(e, self.base)

    def test_each_condition_decides_on_its_own(self):
        good = self.verdict(entry([True] * 61 + [False] * 39, [False] * 100))["rows"]["p"]
        self.assertEqual((good["caught"], good["false_alarm"], good["no_answer"], good["verdict"]), (True, True, True, "pass"))
        self.assertFalse(self.verdict(entry([True] * 59 + [False] * 41, [False] * 100))["rows"]["p"]["caught"])
        self.assertFalse(self.verdict(entry([True] * 100, [True] * 11 + [False] * 89))["rows"]["p"]["false_alarm"])
        self.assertTrue(self.verdict(entry([True] * 100, [True] * 10 + [False] * 90))["rows"]["p"]["false_alarm"])
        self.assertFalse(self.verdict(entry([True] * 100, [False] * 100, pos_errors=5))["rows"]["p"]["no_answer"])

    def test_not_measurable_for_many_errors_or_few_positives(self):
        self.assertEqual(self.verdict(entry([True] * 39, [False] * 100))["overall"], "not measurable")
        self.assertEqual(self.verdict(entry([True] * 100, [False] * 100, pos_errors=12))["overall"], "not measurable")
        self.assertEqual(self.verdict(entry([True] * 100, [False] * 100))["overall"], "pass")

    def test_limits_hold_exactly_on_the_boundary(self):
        self.assertTrue(report.beating_conditions(60, 100, 0, 100, 0, 100, 50, 100, 0, 100)[0])
        self.assertTrue(report.beating_conditions(96, 160, 0, 160, 0, 100, 80, 160, 0, 100)[0])
        self.assertFalse(report.beating_conditions(59, 100, 0, 100, 0, 100, 50, 100, 0, 100)[0])
        self.assertTrue(report.beating_conditions(0, 40, 0, 40, 16, 40, 0, 40, 14, 40)[1])
        self.assertFalse(report.beating_conditions(0, 40, 0, 40, 17, 40, 0, 40, 14, 40)[1])
        self.assertTrue(report.beating_conditions(0, 100, 2, 100, 0, 1, 0, 1, 0, 1)[2])
        self.assertFalse(report.beating_conditions(0, 100, 3, 100, 0, 1, 0, 1, 0, 1)[2])

    def test_baseline_is_narrowed_to_the_classes_the_judge_ran(self):
        pi, pr = rows("p", 1, ["YES"] * 20 + ["NO"] * 20)  # baseline 20/40 on a shared class
        ni, nr = rows("n", 0, ["NO"] * 40)
        mi, mr = rows("m", 1, ["YES"] * 40)  # a positive class only the baseline ran
        ri, rr = rows("r", 0, ["YES"] * 40)  # a negative class only the baseline ran
        base = followup_report.score(pi + ni + mi + ri, pr | nr | mr | rr)
        ji, jr = rows("p", 1, ["YES"] * 33 + ["NO"] * 7)
        ki, kr = rows("n", 0, ["YES"] * 8 + ["NO"] * 32)
        judge = followup_report.score(ji + ki, jr | kr)
        r = followup_report.pass_bar(judge, base)["rows"][followup_report.ALL_POSITIVES]
        self.assertTrue(r["caught"])  # 82% vs 50% on the shared class; against the pooled 75% it would fail
        self.assertFalse(r["false_alarm"])  # 20% vs a 10% limit; against the pooled 50% baseline it would pass

    def test_shared_function_gives_report_and_followup_the_same_answer(self):
        args = (80, 100, 1, 100, 5, 100, 50, 100, 0, 100)
        self.assertEqual(report.beating_conditions(*args), (True, True, True))
        self.assertEqual(report.beating_conditions(59, 100, 1, 100, 5, 100, 50, 100, 0, 100)[0], False)

    def test_no_answer_rate_counts_the_whole_task(self):
        # 4 no-answers, all on negatives: 4/100 rows fails; the positives alone (0 of 50) would pass
        e = entry([True] * 50, [False] * 46, neg_noans=4)
        self.assertEqual(e["run"], 100)
        self.assertFalse(self.verdict(e)["rows"]["p"]["no_answer"])
        self.assertFalse(self.verdict(e)["rows"][followup_report.ALL_POSITIVES]["no_answer"])
        ok = entry([True] * 50, [False] * 48, neg_noans=2)  # 2/100 sits on the limit
        self.assertTrue(self.verdict(ok)["rows"]["p"]["no_answer"])
        self.assertIn("whole task", followup_report.markdown(self.summary({"j": {**e, "pass_bar": self.verdict(e)}})))

    def test_no_answers_on_positives_are_diluted_by_the_negatives(self):
        pi, pr = rows("p", 1, ["YES"] * 97 + [None] * 3)
        ni, nr = rows("n", 0, ["NO"] * 100)
        lax = {**followup_report.score(pi + ni, pr | nr), "median_s": None}
        self.assertTrue(self.verdict(lax)["rows"]["p"]["no_answer"])  # 3/200 = 1.5%; on the positives alone 3/100 would fail

    def test_no_valid_negative_means_no_verdict_and_no_llm_needed_note(self):
        pi, pr = rows("p", 1, ["YES"] * 98)
        ni, nr = rows("n", 0, [None] * 2)  # every negative unanswered: false alarm 0/0, not 0%
        e = {**followup_report.score(pi + ni, pr | nr), "median_s": None}
        self.assertEqual(self.verdict(e)["overall"], "not measurable")
        perfect = entry([True] * 60, [False] * 60)
        self.assertFalse(followup_report.no_llm_needed({"baseline": perfect, "j": followup_report.score([], {})}))

    def test_stored_environment_must_be_present(self):
        with mock.patch.object(followup_report, "results_digest", return_value="d"):
            with self.assertRaises(SystemExit):
                followup_report.reusable_environment({"environment": {}, "results_digest": "d"})

    def test_calendar_think_shape_four_negative_no_answers_in_240_rows(self):
        self.assertTrue(self.verdict(entry([True] * 120, [False] * 116, neg_noans=4))["rows"]["p"]["no_answer"])
        self.assertFalse(self.verdict(entry([True] * 120, [False] * 115, neg_noans=5))["rows"]["p"]["no_answer"])

    def test_no_llm_needed_when_the_baseline_is_as_good_as_every_judge(self):
        perfect = entry([True] * 60, [False] * 60)
        self.assertTrue(followup_report.no_llm_needed({"baseline": perfect, "j": perfect, "k": entry([True] * 59 + [False], [False] * 60)}))  # a tie counts
        self.assertFalse(followup_report.no_llm_needed({"baseline": entry([True] * 59 + [False], [False] * 60), "j": perfect}))  # a judge catches more
        self.assertFalse(followup_report.no_llm_needed({"baseline": entry([True] * 60, [True] + [False] * 59), "j": perfect}))  # a judge has fewer false alarms
        self.assertFalse(followup_report.no_llm_needed({"baseline": perfect}))  # no judge to compare
        self.assertFalse(followup_report.no_llm_needed({"j": perfect}))  # no baseline
        self.assertTrue(followup_report.no_llm_needed({"baseline": perfect, "fasttext": entry([True] * 10 + [False] * 50, [False] * 60), "j": perfect}))  # fasttext is a baseline, not a judge
        md = followup_report.markdown({"tasks": {"t": {"judges": {"baseline": perfect, "j": perfect}, "no_llm_needed": True}}, "appended": {}})
        self.assertIn("No LLM needed", md)

    def test_every_rate_in_the_markdown_carries_its_interval(self):
        md = followup_report.markdown(self.summary({"baseline": self.base, "j": entry([True] * 3 + [False], [False] * 4)}))
        self.assertNotRegex(md, r"\d+/\d+ = \d+%(?! \[)")

    def test_stored_environment_is_reused_only_for_the_same_results(self):
        stored = {"environment": {"python": "x"}, "results_digest": "d1"}
        with mock.patch.object(followup_report, "results_digest", return_value="d1"):
            self.assertEqual(followup_report.reusable_environment(stored), {"python": "x"})
        with mock.patch.object(followup_report, "results_digest", return_value="d2"):
            with self.assertRaises(SystemExit) as cm:
                followup_report.reusable_environment(stored)
        self.assertIn("--live-environment", str(cm.exception))
        with self.assertRaises(SystemExit):  # a summary written before the digest existed
            followup_report.reusable_environment({"environment": {}})

    def test_digest_changes_with_any_results_file_even_one_without_measured_at(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(followup_report, "RESULTS", pathlib.Path(d)):
            (pathlib.Path(d) / "baseline__langid.jsonl").write_text('{"id": "a"}\n')
            before = followup_report.results_digest()
            self.assertEqual(before, followup_report.results_digest())
            (pathlib.Path(d) / "baseline__langid.jsonl").write_text('{"id": "b"}\n')
            self.assertNotEqual(before, followup_report.results_digest())

    def test_committed_environment_matches_the_committed_results(self):
        stored = json.loads((followup_report.RESULTS / "followup_summary.json").read_text(encoding="utf-8"))
        self.assertEqual(followup_report.reusable_environment(stored), stored["environment"])

    def test_baseline_carries_no_verdict_and_markdown_lists_the_rest(self):
        summary = self.summary({"baseline": self.base, "j": {**entry([True] * 100, [False] * 100), "pass_bar": self.verdict(entry([True] * 100, [False] * 100))}})
        md = followup_report.markdown(summary)
        self.assertIn("| j | **overall** | | | | **pass** |", md)
        self.assertNotIn("| baseline | **overall**", md)

    def test_every_baseline_judge_carries_no_pass_bar(self):
        stored = json.loads((followup_report.RESULTS / "followup_summary.json").read_text(encoding="utf-8"))
        judges = stored["tasks"]["langid"]["judges"]
        self.assertNotIn("pass_bar", judges["baseline"])
        self.assertNotIn("pass_bar", judges["fasttext"])
        self.assertIn("pass_bar", judges["claude_api_think"])

    def test_committed_entries_keep_the_counts_the_charts_read(self):
        stored = json.loads((followup_report.RESULTS / "followup_summary.json").read_text(encoding="utf-8"))
        for t in stored["tasks"].values():
            for e in t["judges"].values():
                for c in [*e["pos"].values(), *e["neg"].values(), e["all_pos"], e["all_neg"]]:
                    self.assertLessEqual({"k", "n"}, set(c))

    def test_committed_summary_keeps_its_keys_and_environment(self):
        stored = json.loads((followup_report.RESULTS / "followup_summary.json").read_text(encoding="utf-8"))
        rebuilt = followup_report.build(stored["environment"])
        self.assertEqual(rebuilt, stored)


class CalendarTests(unittest.TestCase):
    def setUp(self):
        self.items = datasets.TASKS["calendar"]()

    def test_truth_is_recomputed_from_the_text(self):
        for it in self.items:
            self.assertEqual(calendar_task.consistent(it["text"]), it["label"] == 0, it["id"])

    def test_every_inconsistent_item_has_a_consistent_twin(self):
        pairs = {}
        for it in self.items:
            pairs.setdefault(it["meta"]["pair_id"], set()).add(it["label"])
        self.assertTrue(all(v == {0, 1} for v in pairs.values()))

    def test_era_table_and_weekdays_against_known_dates(self):
        self.assertEqual(calendar_task.era_to_year("令和", 7), 2025)
        self.assertEqual(calendar_task.era_to_year("昭和", 50), 1975)
        self.assertEqual(calendar_task.weekday_name(2026, 11, 28), "土")
        self.assertEqual(datetime.date(2026, 11, 28).strftime("%A"), "Saturday")

    def test_tax_is_rounded_down(self):
        self.assertEqual(calendar_task.invoice_consistent([(1255, 1)]), (1255, 125, 1380))

    def test_no_dated_statement_precedes_the_gregorian_calendar(self):
        for it in self.items:
            if it["cls"] in ("era_year", "neg_era_year"):
                self.assertGreaterEqual(calendar_task.era_to_year(it["meta"]["era"], it["meta"]["era_year"]), calendar_task.GREGORIAN_FROM, it["id"])

    def test_no_era_year_sits_in_a_changeover_year(self):
        last = {e: n for e, _, n in calendar_task.ERAS}
        for it in self.items:
            if it["cls"] in ("era_year", "neg_era_year"):
                self.assertNotIn(it["meta"]["era_year"], (1, last[it["meta"]["era"]]), it["id"])


if __name__ == "__main__":
    unittest.main()
