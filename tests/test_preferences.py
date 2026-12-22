import json
import tempfile
import unittest
from pathlib import Path

import services.preferences as prefs


class TestPreferences(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.path = Path(self.temp_dir.name) / "prefs.json"
        prefs.PREFS_FILE = self.path

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_defaults(self):
        result = prefs.get_preferences(1)
        self.assertIsNone(result["bible_language"])
        self.assertTrue(result["daily_verse_enabled"])
        self.assertIsNone(result["daily_verse_language"])

    def test_save_and_load(self):
        prefs.set_preference(1, "bible_language", "english")
        result = prefs.get_preferences(1)
        self.assertEqual(result["bible_language"], "english")

    def test_user_isolation(self):
        prefs.set_preference(1, "bible_language", "english")
        prefs.set_preference(2, "bible_language", "amharic")
        self.assertEqual(
            prefs.get_preferences(1)["bible_language"], "english"
        )
        self.assertEqual(
            prefs.get_preferences(2)["bible_language"], "amharic"
        )

    def test_missing_file(self):
        self.assertFalse(self.path.exists())
        result = prefs.get_preferences(5)
        self.assertEqual(result["bible_language"], None)
        self.assertTrue(result["daily_verse_enabled"])

    def test_corrupted_file(self):
        self.path.write_text("{bad json", encoding="utf-8")
        result = prefs.get_preferences(7)
        self.assertIsNone(result["bible_language"])

    def test_enable_disable_daily(self):
        prefs.set_preference(3, "daily_verse_enabled", False)
        self.assertFalse(
            prefs.get_preferences(3)["daily_verse_enabled"]
        )
        prefs.set_preference(3, "daily_verse_enabled", True)
        self.assertTrue(
            prefs.get_preferences(3)["daily_verse_enabled"]
        )

    def test_daily_language(self):
        prefs.set_preference(4, "daily_verse_language", "amharic")
        self.assertEqual(
            prefs.get_preferences(4)["daily_verse_language"],
            "amharic",
        )


if __name__ == "__main__":
    unittest.main()