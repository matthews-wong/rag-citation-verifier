import unittest

from citecheck.citations import parse_answer


class ParseAnswerTest(unittest.TestCase):
    def test_extracts_citations_and_quotes(self):
        (s,) = parse_answer('Run "make deploy" first [rb:2][ops-1.v2:10].')
        self.assertEqual([c.key for c in s.citations], ["rb:2", "ops-1.v2:10"])
        self.assertEqual(s.quotes, ("make deploy",))

    def test_splits_sentences(self):
        self.assertEqual(len(parse_answer("One thing. Two things! Three?")), 3)

    def test_short_fragment_is_not_a_claim(self):
        (s,) = parse_answer("See below.")
        self.assertFalse(s.is_claim)

    def test_citation_tokens_do_not_count_as_words(self):
        (s,) = parse_answer("Yes [a:1][a:2][a:3][a:4].")
        self.assertFalse(s.is_claim)

    def test_empty_answer(self):
        self.assertEqual(parse_answer("  "), [])


if __name__ == "__main__":
    unittest.main()
