import unittest

from services.christian_history import (
    HISTORY_CATEGORIES,
    get_article,
    get_category,
)


class TestChristianHistory(unittest.TestCase):
    def test_categories_count(self):
        self.assertGreaterEqual(len(HISTORY_CATEGORIES), 7)

    def test_category_has_articles(self):
        for category in HISTORY_CATEGORIES:
            self.assertGreater(len(category["articles"]), 0)

    def test_article_structure(self):
        required = {
            "title",
            "period",
            "intro",
            "background",
            "people",
            "events",
            "significance",
            "lessons",
            "references",
            "sources",
        }
        for category in HISTORY_CATEGORIES:
            for article in category["articles"]:
                self.assertTrue(required.issubset(article.keys()))

    def test_get_category_valid(self):
        self.assertIsNotNone(get_category(0))

    def test_get_category_invalid(self):
        self.assertIsNone(get_category(999))

    def test_get_article_valid(self):
        self.assertIsNotNone(get_article(0, 0))

    def test_get_article_invalid(self):
        self.assertIsNone(get_article(0, 999))
        self.assertIsNone(get_article(999, 0))


if __name__ == "__main__":
    unittest.main()