import sys
import unittest
from pathlib import Path
from unittest.mock import patch

SOURCE_DIRECTORY = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SOURCE_DIRECTORY))

import main


class MainTests(unittest.TestCase):
    @patch("main.save_game")
    def test_finished_game_saves_score_once(self, save_game):
        game = {
            "over": True,
            "saved": False,
            "user_id": 7,
            "score": 25,
            "duration": 30,
        }

        main.save_finished_game(game)
        main.save_finished_game(game)

        save_game.assert_called_once_with(7, 25, 30)
        self.assertTrue(game["saved"])

    @patch("main.save_game")
    def test_anonymous_game_is_not_saved(self, save_game):
        game = {
            "over": True,
            "saved": False,
            "user_id": None,
            "score": 25,
            "duration": 30,
        }

        main.save_finished_game(game)

        save_game.assert_not_called()
        self.assertTrue(game["saved"])


if __name__ == "__main__":
    unittest.main()
