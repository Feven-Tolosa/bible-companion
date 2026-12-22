import unittest

from services.bible_search import (
    highlight,
    search_amharic,
    search_kjv,
)


class TestBibleSearch(unittest.TestCase):
    def test_single_word(self):
        results = search_kjv("Faith")
        self.assertGreater(len(results), 0)
        self.assertIn("reference", results[0])
        self.assertIn("text", results[0])

    def test_phrase(self):
        results = search_kjv("Jesus Christ")
        self.assertGreater(len(results), 0)

    def test_case_insensitive(self):
        lower = search_kjv("love")
        upper = search_kjv("LOVE")
        self.assertEqual(len(lower), len(upper))

    def test_multiple_matching(self):
        results = search_kjv("God")
        self.assertGreater(len(results), 1)

    def test_no_results(self):
        self.assertEqual(search_kjv("zzzznotaword"), [])

    def test_empty(self):
        self.assertEqual(search_kjv(""), [])
        self.assertEqual(search_kjv("   "), [])

    def test_amharic(self):
        results = search_amharic("ፍቅር")
        self.assertGreater(len(results), 0)

    def test_amharic_empty(self):
        self.assertEqual(search_amharic(""), [])

    def test_highlight(self):
        output = highlight("For God so loved", "loved")
        self.assertIn("<b>loved</b>", output)

    def test_limit(self):
        results = search_kjv("the")
        self.assertLessEqual(len(results), 50)


if __name__ == "__main__":
    unittest.main()