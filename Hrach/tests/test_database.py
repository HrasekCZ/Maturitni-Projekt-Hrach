import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

SOURCE_DIRECTORY = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SOURCE_DIRECTORY))

import database


class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.database_path = (
            Path(self.temporary_directory.name) / "test.db"
        )
        self.environment = patch.dict(
            os.environ,
            {"DB_PATH": str(self.database_path)},
        )
        self.environment.start()

    def tearDown(self):
        self.environment.stop()
        self.temporary_directory.cleanup()

    def test_creates_schema_and_rejects_duplicate_user(self):
        self.assertTrue(database.create_user("Hrac", "hash-1"))
        self.assertFalse(database.create_user("Hrac", "hash-2"))

        connection = database.connect_to_database()
        try:
            tables = {
                row[0]
                for row in connection.execute(
                    "SELECT name FROM sqlite_master WHERE type = 'table'"
                )
            }
            self.assertTrue(
                {
                    "uzivatel",
                    "nastaveni",
                    "hra",
                    "tag",
                    "hra_tag",
                }.issubset(tables)
            )
        finally:
            connection.close()

    def test_reads_user_and_saves_game(self):
        self.assertTrue(database.create_user("Hrac", "hash"))
        user = database.get_user_by_name("Hrac")
        self.assertIsNotNone(user)

        database.save_game(user[0], 25, 30)
        scores = database.get_top_scores()

        self.assertEqual(scores[0][0], "Hrac")
        self.assertEqual(scores[0][1], 25)
        self.assertEqual(scores[0][2], 30)

    def test_foreign_keys_are_enabled(self):
        connection = database.connect_to_database()
        try:
            foreign_keys = connection.execute(
                "PRAGMA foreign_keys"
            ).fetchone()[0]
            self.assertEqual(foreign_keys, 1)
        finally:
            connection.close()


if __name__ == "__main__":
    unittest.main()
