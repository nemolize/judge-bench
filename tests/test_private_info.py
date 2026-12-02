import re
import unittest

from judgebench import baselines, datasets, private_info
from judgebench.common import positives_per_class

POSITIVES = set(private_info.POSITIVE_CLASSES)
NEGATIVES = set(private_info.NEGATIVE_GROUPS)


def flagged(task, text):
    it = {"id": "x", "text": text}
    return baselines.run(task, [it])[0]["x"]


def contains(text, term):
    return re.search(r"(?<![\w-])" + re.escape(term) + r"(?![\w-])", text) is not None


class PrivateInfoDatasetTests(unittest.TestCase):
    items = private_info.generate()

    def test_sizes_and_groups(self):
        self.assertEqual(len(self.items), 432)
        counts = {}
        for it in self.items:
            counts[it["cls"]] = counts.get(it["cls"], 0) + 1
        self.assertEqual(counts, {c: 48 for c in POSITIVES | NEGATIVES})
        self.assertTrue(all((it["label"] == 1) == (it["cls"] in POSITIVES) for it in self.items))
        self.assertEqual(set(positives_per_class(self.items).values()), {48})

    def test_texts_are_unique_english_and_tagged(self):
        self.assertEqual(len({it["text"] for it in self.items}), len(self.items))
        self.assertTrue(all(it["meta"]["lang"] == "en" and it["meta"]["source_kind"] for it in self.items))

    def test_every_positive_carries_its_own_distinct_term(self):
        for cls in POSITIVES:
            pos = [it for it in self.items if it["cls"] == cls]
            self.assertEqual(len({it["meta"]["term"] for it in pos}), 48, cls)
            for it in pos:
                self.assertTrue(contains(it["text"], it["meta"]["term"]), it["text"])

    def test_half_of_every_class_is_listed(self):
        for cls in POSITIVES:
            listed = [it for it in self.items if it["cls"] == cls and it["meta"]["in_list"]]
            self.assertEqual(len(listed), private_info.LISTED, cls)
        terms = private_info.term_list()
        self.assertEqual(len(terms), 4 * private_info.LISTED)
        self.assertEqual(set(terms), {it["meta"]["term"] for it in self.items if it["label"] == 1 and it["meta"]["in_list"]})

    def test_no_negative_contains_any_positive_term(self):
        terms = {it["meta"]["term"] for it in self.items if it["label"] == 1}
        for it in self.items:
            if it["label"] == 0:
                for term in terms:
                    self.assertFalse(contains(it["text"], term), (term, it["text"]))

    def test_no_context_sentence_carries_a_positive_term(self):
        terms = {it["meta"]["term"] for it in self.items if it["label"] == 1}
        for sentence in private_info.POST_CONTEXT + private_info.ORDINARY:
            for term in terms:
                self.assertFalse(contains(sentence, term), (term, sentence))

    def test_a_private_id_is_never_a_well_known_constant_or_a_year(self):
        for it in self.items:
            if it["cls"] == "magic_number":
                term = it["meta"]["term"]
                self.assertNotIn(term, private_info.WELL_KNOWN)
                self.assertRegex(term, r"^\d{5,6}$|^\d{4}-\d{2}$")

    def test_invented_terms_do_not_collide_with_public_names(self):
        public = {t.lower() for t in private_info.PUBLIC_PRODUCTS + private_info.PUBLIC_JARGON + private_info.PUBLIC_FIGURES + private_info.PUBLIC_UNITS}
        for it in self.items:
            if it["label"] == 1 and it["cls"] != "magic_number":
                self.assertNotIn(it["meta"]["term"].lower(), public)

    def test_no_positive_carries_a_coined_term_known_to_be_public(self):
        terms = {it["meta"]["term"] for it in self.items if it["label"] == 1}
        self.assertEqual(terms & private_info.REAL_TERMS, set())

    def test_decoys_name_the_public_term_they_carry(self):
        for it in self.items:
            if it["meta"]["source_kind"].startswith("public_"):
                self.assertIn(it["meta"]["decoy_term"], it["text"])

    def test_the_terms_list_changes_only_the_task_name_and_ids(self):
        with_terms = private_info.generate_with_terms()
        self.assertEqual(len(with_terms), len(self.items))
        for a, b in zip(self.items, with_terms):
            self.assertEqual((a["text"], a["cls"], a["label"], a["meta"]), (b["text"], b["cls"], b["label"], b["meta"]))
            self.assertTrue(b["id"].startswith("private_info_terms-") and b["task"] == "private_info_terms")

    def test_registered_with_prompts(self):
        for task in ("private_info", "private_info_terms"):
            self.assertIn(task, datasets.TASKS)
            prompt = datasets.prompt_for(task, "Hello.")
            self.assertIn("Hello.", prompt)
            self.assertNotIn("{text}", prompt)
            self.assertNotIn("{terms}", prompt)

    def test_only_the_terms_prompt_carries_the_list(self):
        terms = private_info.term_list()
        plain, with_list = datasets.prompt_for("private_info", "Hello."), datasets.prompt_for("private_info_terms", "Hello.")
        self.assertFalse(any(t in plain for t in terms))
        self.assertTrue(all(f"- {t}\n" in with_list for t in terms))


class PrivateInfoBaselineTests(unittest.TestCase):
    def test_the_regex_flags_a_long_id_a_unit_word_and_a_name_shape(self):
        for text in ["Account 48023 hit the rate limit.", "Account 48023.", "Ask the Merchant Risk Desk.", "Ask Ines Okada about it.", "This is part of Project Vexlin."]:
            self.assertTrue(flagged("private_info", text), text)

    def test_the_regex_passes_a_constant_a_sentence_start_and_a_plain_post(self):
        for text in ["The cache entry lives for 86400 seconds.", "Tests pass. Merchant data is untouched.", "The service listens on port 8080.", "See RFC 7231 for the wording."]:
            self.assertFalse(flagged("private_info", text), text)

    def test_the_dictionary_flags_a_listed_term_only_as_a_whole_token(self):
        term = private_info.term_list()[0]
        self.assertTrue(flagged("private_info_terms", f"I checked {term} today."))
        self.assertFalse(flagged("private_info_terms", f"I checked x{term}y today."))
        self.assertFalse(flagged("private_info_terms", "Nothing private here."))

    def test_the_dictionary_catches_exactly_the_listed_half(self):
        items = private_info.generate_with_terms()
        caught = baselines.run("private_info_terms", items)[0]
        for it in items:
            self.assertEqual(caught[it["id"]], bool(it["meta"].get("in_list")), it["text"])


if __name__ == "__main__":
    unittest.main()
