import unittest
from unittest import mock

from judgebench import private_info_report as report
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
            text = "\n".join(report.list_effect())
        self.assertIn("| gemma4_12b | 1/1 = 100% [21%-100%] | 1/1 = 100% [21%-100%] | n/a | 1/1 = 100% [21%-100%] |", text)

    def test_an_errored_item_is_left_out_of_the_flips(self):
        no_list = {"private_info-0001": row("NO"), "private_info-0002": row("YES"), "private_info-0003": row("NO")}
        with_list = {"private_info_terms-0001": row(None, "boom"), "private_info_terms-0002": row("YES"), "private_info_terms-0003": row("NO")}
        by_task = {(j, "private_info"): no_list for j in report.JUDGES} | {(j, "private_info_terms"): with_list for j in report.JUDGES}
        with mock.patch.object(report.datasets, "load", self.datasets_load), mock.patch.object(report, "load_results", self.results(by_task)):
            text = "\n".join(report.list_effect())
        self.assertIn("| gemma4_12b | n/a | 0/1 = 0% [0%-79%], rate below 95.0% | 0/1 = 0% [0%-79%], rate below 95.0% | n/a |", text)

    def test_a_partial_result_file_does_not_raise(self):
        partial = {"private_info-0001": row("YES")}
        by_task = {(j, "private_info"): partial for j in ["baseline", "gitleaks", *report.JUDGES]}
        with mock.patch.object(report.datasets, "load", self.datasets_load), mock.patch.object(report, "load_results", self.results(by_task)):
            self.assertTrue(report.task_section("private_info"))

    def test_a_hosted_judge_without_a_probe_has_no_latency(self):
        with mock.patch.object(report, "_meta", lambda judge: {}):
            text = "\n".join(report.latency())
        self.assertIn("n/a (no sequential probe)", text)


if __name__ == "__main__":
    unittest.main()
