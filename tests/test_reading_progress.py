import json
import tempfile
import unittest
from pathlib import Path

import services.reading_progress as rp


class TestReadingProgress(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.path = Path(self.temp_dir.name) / "progress.json"
        rp.PREFS_FILE = self.path

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_mark_chapter(self):
        added = rp.mark_chapter(1, "en", "old", 0, 1)
        self.assertTrue(added)
        self.assertEqual(len(rp.get_completed(1)), 1)

    def test_prevent_duplicate(self):
        rp.mark_chapter(1, "en", "old", 0, 1)
        added = rp.mark_chapter(1, "en", "old", 0, 1)
        self.assertFalse(added)
        self.assertEqual(len(rp.get_completed(1)), 1)

    def test_remove(self):
        rp.mark_chapter(1, "en", "old", 0, 1)
        result = rp.remove_chapter(1, 0)
        self.assertTrue(result)
        self.assertEqual(len(rp.get_completed(1)), 0)

    def test_user_isolation(self):
        rp.mark_chapter(1, "en", "old", 0, 1)
        rp.mark_chapter(2, "en", "old", 0, 2)
        self.assertEqual(len(rp.get_completed(1)), 1)
        self.assertEqual(len(rp.get_completed(2)), 1)

    def test_stats(self):
        rp.mark_chapter(1, "en", "old", 0, 1)
        stats = rp.get_stats(1)
        self.assertEqual(stats["total_completed"], 1)
        self.assertEqual(stats["ot_completed"], 1)
        self.assertGreater(stats["total_chapters"], 1000)

    def test_missing_file(self):
        self.assertFalse(self.path.exists())
        self.assertEqual(rp.get_completed(9), [])

    def test_corrupted_file(self):
        self.path.write_text("{bad", encoding="utf-8")
        self.assertEqual(rp.get_completed(10), [])

    def test_book_name(self):
        name = rp.book_name("en", "old", 0)
        self.assertEqual(name, "Genesis")


if __name__ == "__main__":
    unittest.main()