import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

from werkzeug.security import check_password_hash, generate_password_hash

SOURCE_DIRECTORY = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SOURCE_DIRECTORY))
os.environ.setdefault("FLASK_SECRET_KEY", "test-secret")

from current_player import (
    clear_current_player,
    get_current_player,
    set_current_player,
)
import web_app


class WebAppTests(unittest.TestCase):
    """Ověří webové přihlášení a zobrazení výsledků bez externí databáze."""

    def setUp(self):
        web_app.app.config.update(TESTING=True, SECRET_KEY="test-secret")
        self.client = web_app.app.test_client()
        clear_current_player()

    def tearDown(self):
        clear_current_player()

    def test_information_pages_open(self):
        for page in ("/", "/diagramy", "/pravidla", "/login", "/register"):
            with self.subTest(page=page):
                response = self.client.get(page)
                self.assertEqual(response.status_code, 200)

    @patch("web_app.create_user", return_value=True)
    def test_registration_saves_a_password_hash(self, create_user):
        response = self.client.post(
            "/register",
            data={"jmeno": "Hrac", "heslo": "tajneheslo123"},
        )

        self.assertEqual(response.status_code, 302)
        name, password_hash = create_user.call_args.args
        self.assertEqual(name, "Hrac")
        self.assertTrue(check_password_hash(password_hash, "tajneheslo123"))

    @patch("web_app.get_user_by_name")
    def test_login_stores_user_in_session(self, get_user_by_name):
        get_user_by_name.return_value = (
            7,
            "Hrac",
            generate_password_hash("tajneheslo123"),
        )

        response = self.client.post(
            "/login",
            data={"jmeno": "Hrac", "heslo": "tajneheslo123"},
        )

        self.assertEqual(response.status_code, 302)
        with self.client.session_transaction() as user_session:
            self.assertEqual(user_session["user_id"], 7)
            self.assertEqual(user_session["jmeno"], "Hrac")
        self.assertEqual(get_current_player().user_id, 7)
        self.assertEqual(get_current_player().name, "Hrac")

    @patch("web_app.get_user_by_name")
    def test_invalid_password_does_not_log_in(self, get_user_by_name):
        get_user_by_name.return_value = (
            7,
            "Hrac",
            generate_password_hash("tajneheslo123"),
        )

        response = self.client.post(
            "/login",
            data={"jmeno": "Hrac", "heslo": "spatneheslo"},
        )

        self.assertEqual(response.status_code, 200)
        with self.client.session_transaction() as user_session:
            self.assertNotIn("user_id", user_session)
        self.assertIsNone(get_current_player())

    def test_logout_clears_current_player(self):
        with self.client.session_transaction() as user_session:
            user_session["user_id"] = 7
            user_session["jmeno"] = "Hrac"

        set_current_player(7, "Hrac")
        response = self.client.get("/logout")

        self.assertEqual(response.status_code, 302)
        self.assertIsNone(get_current_player())

    @patch(
        "web_app.get_top_scores",
        return_value=[("Hrac", 25, 30, "2026-12-01")],
    )
    def test_leaderboard_shows_database_results(self, get_top_scores):
        response = self.client.get("/leaderboard")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Hrac", response.data)
        self.assertIn(b"25", response.data)
        get_top_scores.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
