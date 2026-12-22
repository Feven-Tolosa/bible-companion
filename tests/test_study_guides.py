import unittest

from services.study_guides import (
    STUDY_CATEGORIES,
    get_category,
    get_lesson,
)


class TestStudyGuides(unittest.TestCase):
    def test_categories_exist(self):
        self.assertGreaterEqual(len(STUDY_CATEGORIES), 8)

    def test_category_has_lessons(self):
        for category in STUDY_CATEGORIES:
            self.assertGreater(len(category["lessons"]), 0)

    def test_lesson_structure(self):
        required = {
            "title",
            "intro",
            "objectives",
            "passages",
            "explanation",
            "key_lessons",
            "questions",
            "applications",
            "summary",
        }
        for category in STUDY_CATEGORIES:
            for lesson in category["lessons"]:
                self.assertTrue(required.issubset(lesson.keys()))

    def test_get_category_valid(self):
        category = get_category(0)
        self.assertIsNotNone(category)

    def test_get_category_invalid(self):
        self.assertIsNone(get_category(999))

    def test_get_lesson_valid(self):
        lesson = get_lesson(0, 0)
        self.assertIsNotNone(lesson)

    def test_get_lesson_invalid(self):
        self.assertIsNone(get_lesson(0, 999))
        self.assertIsNone(get_lesson(999, 0))


if __name__ == "__main__":
    unittest.main()