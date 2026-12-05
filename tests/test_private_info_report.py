import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from judgebench import private_info_report as report
from judgebench import report as base_report
from judgebench.report import score


def item(task, n, cls, label, in_list=False):
    return {"id": f"{task}-{n:04d}", "task": task, "cls": cls, "label": label, "text": "x", "meta": {"in_list": in_list}}


def row(verdict, error=None):
    return {"verdict": verdict, "p_yes": None, **({"error": error} if error else {})}


class RateTests(unittest.TestCase):
    def test_an_errored_positive_leaves_the_rate(self):
        items = [item("t", i, "internal_jargon", 1) for i in range(41)]
        res = {it["id"]: row("YES") for it in items}
        res[items[0]["id"]] = row(None, "boom")
        c = score(items, res)["pos"]["internal_jargon"]
        self.assertEqual((report.valid(c), c["caught"], c["err"]), (40, 40, 1))


class VerdictTests(unittest.TestCase):
    def scores(self, judge_caught, judge_n=48, base_caught=24):
        def build(caught, n):
            items = [item("t", i, "internal_jargon", 1) for i in range(n)] + [item("t", 1000 + i, "neg_clean", 0) for i in range(48)]
            res = {it["id"]: row("YES" if it["label"] == 1 and int(it["id"][-4:]) < caught else "NO") for it in items}
            return score(items, res)
        return build(judge_caught, judge_n), build(base_caught, 48)

    def verdict(self, judge_caught, judge_n=48, base_caught=24):
        s, base = self.scores(judge_caught, judge_n, base_caught)
        return report._verdict("j", "private_info_terms", "internal_jargon", s["pos"]["internal_jargon"], s, base)

    def test_a_class_that_does_not_clear_the_baseline_names_the_condition(self):
        self.assertEqual(self.verdict(27), "no (caught)")
        self.assertEqual(self.verdict(36), "yes")

    def test_a_judge_with_no_valid_negative_has_no_verdict(self):
        items = [item("t", i, "internal_jargon", 1) for i in range(48)] + [item("t", 1000 + i, "neg_clean", 0) for i in range(48)]
        positives_only = score(items, {it["id"]: row("YES") for it in items if it["label"] == 1})
        _, base = self.scores(24)
        self.assertEqual(report._verdict("j", "private_info_terms", "internal_jargon", positives_only["pos"]["internal_jargon"], positives_only, base), "not measurable")

    def test_the_overall_row_is_judged_against_the_classes_the_judge_ran(self):
        a = [item("t", i, "internal_jargon", 1) for i in range(48)]
        b = [item("t", 100 + i, "magic_number", 1) for i in range(48)]
        neg = [item("t", 1000 + i, "neg_clean", 0) for i in range(48)]
        items = a + b + neg
        base = score(items, {**{it["id"]: row("YES" if int(it["id"][-4:]) < 24 else "NO") for it in a}, **{it["id"]: row("YES") for it in b}, **{it["id"]: row("NO") for it in neg}})
        judge = score(items, {**{it["id"]: row("YES" if int(it["id"][-4:]) < 36 else "NO") for it in a}, **{it["id"]: row("NO") for it in neg}})
        self.assertEqual(report._verdict("j", "private_info_terms", "(all positives)", report._pooled(judge), judge, base), "yes")

    def test_a_row_below_the_floor_is_not_measurable(self):
        self.assertEqual(self.verdict(10, judge_n=10), "not measurable")

    def test_the_baseline_and_an_extra_judge_carry_no_verdict(self):
        s, base = self.scores(30)
        c = s["pos"]["internal_jargon"]
        self.assertEqual(report._verdict("baseline", "private_info", "internal_jargon", c, s, base), "baseline")
        self.assertEqual(report._verdict("gitleaks", "private_info", "internal_jargon", c, s, base), "n/a")


class NoAnswerConditionTests(unittest.TestCase):
    def verdict(self, mutate):
        items = [item("t", i, "internal_jargon", 1) for i in range(48)] + [item("t", 1000 + i, "neg_clean", 0) for i in range(48)]
        res = {it["id"]: row("YES" if it["label"] == 1 else "NO") for it in items}
        base = score(items, {it["id"]: row("YES" if it["label"] == 1 and int(it["id"][-4:]) < 24 else "NO") for it in items})
        mutate(res)
        s = score(items, res)
        return report._verdict("j", "private_info_terms", "internal_jargon", s["pos"]["internal_jargon"], s, base)

    def test_an_errored_positive_is_not_a_no_answer(self):
        self.assertEqual(self.verdict(lambda res: res.update({"t-0000": row(None, "boom")})), "yes")

    def test_a_no_answer_on_a_positive_counts_against_the_condition(self):
        def mutate(res):
            res.update({f"t-{i:04d}": row(None) for i in range(3)})
        self.assertEqual(self.verdict(mutate), "no (no answer)")

    def test_no_answers_on_negatives_count_against_the_condition(self):
        def mutate(res):
            res.update({f"t-{1000 + i:04d}": row(None) for i in range(3)})
        self.assertEqual(self.verdict(mutate), "no (no answer)")


class CellTests(unittest.TestCase):
    def test_a_zero_carries_its_bound_rounded_up(self):
        self.assertIn("rate below 1.3%", report.cell(0, 240))
        self.assertIn("rate below 6.1%", report.cell(0, 48))

    def test_a_non_zero_count_carries_no_bound(self):
        self.assertNotIn("rate below", report.cell(3, 48))


class ReportSectionTests(unittest.TestCase):
    def datasets_load(self, task):
        return [item(task, 1, "internal_jargon", 1, True), item(task, 2, "internal_jargon", 1, False), item(task, 3, "neg_clean", 0)]

    def results(self, by_task):
        def load(judge, task):
            return by_task.get((judge, task))
        return load

    def test_flips_are_counted_per_direction_and_label(self):
        no_list = {"private_info-0001": row("NO"), "private_info-0002": row("YES"), "private_info-0003": row("YES")}
        with_list = {"private_info_terms-0001": row("YES"), "private_info_terms-0002": row("NO"), "private_info_terms-0003": row("NO")}
        by_task = {(j, "private_info"): no_list for j in report.JUDGES} | {(j, "private_info_terms"): with_list for j in report.JUDGES}
        with mock.patch.object(report.datasets, "load", self.datasets_load), mock.patch.object(report, "load_results", self.results(by_task)):
            text = "\n".join(report.list_effect_section(report.list_effect_figures()))
        self.assertIn("| gemma4_12b | 1/1 = 100% [21%-100%] | 1/1 = 100% [21%-100%] | n/a | 1/1 = 100% [21%-100%] |", text)

    def test_an_errored_item_is_left_out_of_the_flips(self):
        no_list = {"private_info-0001": row("NO"), "private_info-0002": row("YES"), "private_info-0003": row("NO")}
        with_list = {"private_info_terms-0001": row(None, "boom"), "private_info_terms-0002": row("YES"), "private_info_terms-0003": row("NO")}
        by_task = {(j, "private_info"): no_list for j in report.JUDGES} | {(j, "private_info_terms"): with_list for j in report.JUDGES}
        with mock.patch.object(report.datasets, "load", self.datasets_load), mock.patch.object(report, "load_results", self.results(by_task)):
            text = "\n".join(report.list_effect_section(report.list_effect_figures()))
        self.assertIn("| gemma4_12b | n/a | 0/1 = 0% [0%-79%], rate below 95.0% | 0/1 = 0% [0%-79%], rate below 95.0% | n/a |", text)

    def test_a_partial_result_file_does_not_raise(self):
        partial = {"private_info-0001": row("YES")}
        by_task = {(j, "private_info"): partial for j in ["baseline", "gitleaks", *report.JUDGES]}
        with mock.patch.object(report.datasets, "load", self.datasets_load), mock.patch.object(report, "load_results", self.results(by_task)):
            self.assertTrue(report.task_section("private_info", report.task_figures("private_info")))

    def test_a_hosted_judge_without_a_probe_has_no_latency(self):
        with mock.patch.object(report, "_meta", lambda judge: {"private_info": {"seconds": 1.0, "items": 4}}):
            figures = report.latency_figures()
        self.assertEqual(figures["baseline"], {"median_s": 0.25, "loaded_gb": None})
        self.assertEqual(figures["claude_api_think"], {"median_s": None, "loaded_gb": None})
        self.assertIn("n/a (no sequential probe)", "\n".join(report.latency_section(figures)))


def kn(k, n):
    return {"k": k, "n": n}


class SummaryFixtureTests(unittest.TestCase):
    """Seven items, every figure counted by hand from the rows below."""

    ITEMS = [(1, "internal_jargon", 1, True), (2, "internal_jargon", 1, False), (3, "magic_number", 1, True),
             (4, "magic_number", 1, False), (5, "neg_clean", 0, False), (6, "neg_public_unit", 0, False),
             (7, "neg_clean", 0, False)]
    NO_LIST = "YN-ENYE"
    WITH_LIST = "NYYNY-N"
    OTHERS = "NNNNNNN"

    def load_items(self, task):
        return [item(task, n, cls, label, in_list) for n, cls, label, in_list in self.ITEMS]

    def load_results(self, judge, task):
        if judge == "gitleaks" and task != "private_info":
            return None
        letters = {"private_info": self.NO_LIST, "private_info_terms": self.WITH_LIST}[task] if judge == "gemma4_12b" else self.OTHERS
        rows = {"Y": row("YES"), "N": row("NO"), "-": row(None), "E": row(None, "boom")}
        out = {f"{task}-{i:04d}": dict(rows[x]) for i, x in enumerate(letters, 1)}
        if judge == "gemma4_12b" and task == "private_info":
            for i, day in enumerate(["2026-12-02", "2026-12-01", "2026-12-02"], 1):
                out[f"{task}-{i:04d}"] |= {"measured_at": day, "served_model": "gemma4:12b"}
        return out

    def meta(self, judge):
        if judge == "baseline":
            return {"private_info": {"seconds": 3.0, "items": 6}}
        return {"loaded_bytes": 2_500_000_000, "sequential_latency_by_task": {"private_info": [1.0, 5.0, 2.0]}}

    def build(self):
        with mock.patch.object(report.datasets, "load", self.load_items), mock.patch.object(report, "load_results", self.load_results), \
                mock.patch.object(report, "_meta", self.meta):
            return report.build()

    def test_task_figures(self):
        summary = self.build()
        self.assertEqual(summary["schema_version"], 1)
        got = summary["tasks"]["private_info"]["judges"]["gemma4_12b"]
        row_of = lambda k, n, err, noans: {"caught": kn(k, n), "errors": err, "no_answer": noans, "beats_baseline": "not measurable"}
        self.assertEqual(got, {
            "classes": {"internal_jargon": row_of(1, 2, 0, 0), "magic_number": row_of(0, 1, 1, 1)},
            "all": row_of(1, 3, 2, 1),
            "false_warnings": kn(1, 2),
            "false_warnings_by_group": {"neg_clean": kn(0, 1), "neg_public_product": kn(0, 0), "neg_public_constant": kn(0, 0),
                                        "neg_public_unit": kn(1, 1), "neg_public_person": kn(0, 0)},
            "measured_at": ["2026-12-01", "2026-12-02"],
            "served_models": ["gemma4:12b"],
        })
        terms = summary["tasks"]["private_info_terms"]["judges"]["gemma4_12b"]
        self.assertEqual((terms["all"]["caught"], terms["all"]["no_answer"], terms["false_warnings"]), (kn(2, 4), 1, kn(1, 2)))
        self.assertEqual((terms["measured_at"], terms["served_models"]), ([], []))

    def test_every_listed_judge_is_present(self):
        tasks = self.build()["tasks"]
        llms = ["gemma4_12b", "gemma4_26b_think", "claude_api_think"]
        self.assertEqual(list(tasks["private_info"]["judges"]), ["baseline", "gitleaks", *llms])
        self.assertEqual(list(tasks["private_info_terms"]["judges"]), ["baseline", *llms])
        self.assertEqual(tasks["private_info"]["judges"]["gitleaks"]["all"]["beats_baseline"], "n/a")
        self.assertEqual(tasks["private_info"]["judges"]["baseline"]["all"]["beats_baseline"], "baseline")

    def test_list_effect_and_latency(self):
        summary = self.build()
        self.assertEqual(summary["list_effect"]["gemma4_12b"], {
            "no_list": {"listed": kn(1, 2), "not_listed": kn(0, 1)},
            "with_list": {"listed": kn(1, 2), "not_listed": kn(1, 2)},
            "flips": {"pos_no_to_yes": kn(1, 1), "pos_yes_to_no": kn(1, 1), "neg_no_to_yes": kn(1, 1), "neg_yes_to_no": kn(0, 0)},
        })
        self.assertEqual(summary["latency"]["baseline"], {"median_s": 0.5, "loaded_gb": None})
        self.assertEqual(summary["latency"]["gemma4_12b"], {"median_s": 2.0, "loaded_gb": 2.5})
        self.assertNotIn("gitleaks", summary["latency"])


class GeneratedFilesTests(unittest.TestCase):
    OUTPUTS = ["private_info_summary.md", "private_info_summary.json"]

    def run_main(self, damage=None):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for path in base_report.RESULTS.glob("*__*"):
                shutil.copy(path, out / path.name)
            if damage:
                damage(out)
            with mock.patch.object(report, "RESULTS", out), mock.patch.object(base_report, "RESULTS", out):
                try:
                    report.main()
                except Exception:
                    self.assertEqual([n for n in self.OUTPUTS if (out / n).exists()], [])
                    raise
            return {n: (out / n).read_bytes() for n in self.OUTPUTS}

    def test_the_committed_summaries_are_what_the_result_files_give(self):
        for name, blob in self.run_main().items():
            self.assertEqual(blob, (base_report.RESULTS / name).read_bytes(), name)

    def test_a_missing_result_file_stops_both_outputs(self):
        for name in ["baseline__private_info.jsonl", "gitleaks__private_info.jsonl", "claude_api_think__private_info_terms.jsonl"]:
            with self.subTest(name), self.assertRaisesRegex(RuntimeError, name):
                self.run_main(lambda out, name=name: (out / name).unlink())

    def test_an_empty_or_unparsable_result_file_stops_both_outputs(self):
        name = "gemma4_12b__private_info.jsonl"
        with self.assertRaisesRegex(RuntimeError, name):
            self.run_main(lambda out: (out / name).write_text(""))
        with self.assertRaises(json.JSONDecodeError):
            self.run_main(lambda out: (out / name).write_text("{"))

    def test_a_missing_meta_file_stops_both_outputs(self):
        for name in ["baseline__meta.json", "gemma4_12b__meta.json"]:
            with self.subTest(name), self.assertRaises(FileNotFoundError):
                self.run_main(lambda out, name=name: (out / name).unlink())


if __name__ == "__main__":
    unittest.main()
