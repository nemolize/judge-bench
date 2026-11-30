import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from judgebench import run


class FakeJudge:
    name = "fake"

    def __init__(self, loaded):
        self.loaded = loaded

    def loaded_bytes(self):
        return self.loaded


class LoadedBytesTests(unittest.TestCase):
    def run_with(self, stored, loaded):
        with tempfile.TemporaryDirectory() as tmp:
            meta = Path(tmp) / "fake__meta.json"
            if stored is not None:
                meta.write_text(json.dumps({"loaded_bytes": stored}))
            with mock.patch.object(run, "RESULTS", Path(tmp)), \
                    mock.patch.object(run.judges, "make", return_value=FakeJudge(loaded)), \
                    mock.patch.object(run.datasets, "load", return_value=[]):
                run.run_judge("fake", ["honorific"])
            return json.loads(meta.read_text()).get("loaded_bytes")

    def test_a_judge_that_cannot_measure_keeps_the_stored_reading(self):
        self.assertEqual(self.run_with(123, None), 123)

    def test_a_new_reading_replaces_the_stored_one(self):
        self.assertEqual(self.run_with(123, 456), 456)

    def test_no_reading_anywhere_stays_absent(self):
        self.assertIsNone(self.run_with(None, None))


class ClassFilterTests(unittest.TestCase):
    ITEMS = [{"id": "a1", "cls": "a", "text": "x"}, {"id": "a2", "cls": "a", "text": "x"}, {"id": "b1", "cls": "b", "text": "x"}, {"id": "b2", "cls": "b", "text": "x"}]
    STORED = [{"id": "a1", "verdict": "YES", "p_yes": 1.0}, {"id": "a2", "verdict": None, "error": "old"},
              {"id": "b1", "verdict": "NO", "p_yes": 0.0}, {"id": "b2", "verdict": None, "error": "old"}]

    class Judge:
        name = "fake"

        def loaded_bytes(self):
            return None

        def ask(self, prompt):
            return {"verdict": "NO", "p_yes": 0.1, "latency_s": 0.1}

    def rerun(self, only):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(run, "RESULTS", Path(tmp)), \
                mock.patch.object(run.judges, "make", return_value=self.Judge()), \
                mock.patch.object(run.datasets, "load", return_value=self.ITEMS), \
                mock.patch.object(run.datasets, "prompt_for", side_effect=lambda task, text: text), \
                mock.patch.dict(run.os.environ, {"JUDGEBENCH_ONLY_CLS": only} if only else {}, clear=False):
            if not only:
                run.os.environ.pop("JUDGEBENCH_ONLY_CLS", None)
            out = Path(tmp) / "fake__t.jsonl"
            run.write_jsonl(out, self.STORED)
            run.run_judge("fake", ["t"])
            return {r["id"]: r for r in run.read_jsonl(out)}

    def test_filtered_rerun_keeps_the_error_rows_of_other_classes(self):
        rows = self.rerun("a")
        self.assertEqual(set(rows), {"a1", "a2", "b1", "b2"})
        self.assertEqual(rows["b2"].get("error"), "old")
        self.assertEqual(rows["a1"]["verdict"], "YES")
        self.assertNotIn("error", rows["a2"])

    def test_unfiltered_rerun_retries_every_error_row(self):
        rows = self.rerun(None)
        self.assertEqual(set(rows), {"a1", "a2", "b1", "b2"})
        self.assertFalse(any(r.get("error") for r in rows.values()))


if __name__ == "__main__":
    unittest.main()
