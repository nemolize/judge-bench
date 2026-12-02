import unittest

from judgebench import private_info_report as report


def rows(labels, verdicts):
    items = [{"id": f"x{i}", "label": label} for i, label in enumerate(labels)]
    res = {f"x{i}": {"verdict": v} if v != "error" else {"verdict": None, "error": "boom"} for i, v in enumerate(verdicts)}
    return items, res


class CountsTests(unittest.TestCase):
    def test_a_no_answer_on_a_positive_stays_in_the_denominator(self):
        items, res = rows([1, 1, 1], ["YES", None, "error"])
        self.assertEqual(report.counts(items, res, lambda it: True), (1, 3, 2))

    def test_a_no_answer_on_a_negative_leaves_the_denominator(self):
        items, res = rows([0, 0, 0], ["YES", "NO", None])
        self.assertEqual(report.counts(items, res, lambda it: True), (1, 2, 1))

    def test_a_zero_prints_its_bound(self):
        self.assertIn("rate below 6.1%", report.cell(0, 48))
        self.assertNotIn("rate below", report.cell(3, 48))


if __name__ == "__main__":
    unittest.main()
