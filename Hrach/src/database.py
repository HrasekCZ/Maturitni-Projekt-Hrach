import os
from pathlib import Path
import sqlite3


PROJECT_DIRECTORY = Path(__file__).resolve().parent.parent
DEFAULT_DATABASE_PATH = PROJECT_DIRECTORY / "database" / "whack_a_mole.db"
SCHEMA_PATH = PROJECT_DIRECTORY / "database" / "tabulky.sql"


def connect_to_database() -> sqlite3.Connection:
    """Otevře SQLite databázi a vytvoří tabulky, pokud ještě neexistují."""
    database_path = Path(os.environ.get("DB_PATH", DEFAULT_DATABASE_PATH))
    database_path.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(database_path)
    connection.execute("PRAGMA foreign_keys = ON")
    connection.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
    return connection


def create_user(name: str, password_hash: str) -> bool:
    """Uloží nového uživatele; při již obsazeném jménu vrátí False."""
    connection = connect_to_database()
    try:
        cursor = connection.execute(
            """
            INSERT INTO uzivatel (jmeno, heslo_hash)
            VALUES (?, ?)
            ON CONFLICT(jmeno) DO NOTHING
            """,
            (name, password_hash),
        )
        connection.commit()
        return cursor.rowcount == 1
    finally:
        connection.close()


def get_user_by_name(name: str):
    """Vrátí ID, jméno a hash hesla uživatele, nebo None."""
    connection = connect_to_database()
    try:
        cursor = connection.execute(
            "SELECT id, jmeno, heslo_hash FROM uzivatel WHERE jmeno = ?",
            (name,),
        )
        return cursor.fetchone()
    finally:
        connection.close()


def get_top_scores():
    """Načte dvacet nejlepších her včetně jména hráče."""
    connection = connect_to_database()
    try:
        cursor = connection.execute(
            """
            SELECT u.jmeno, h.score, h.delka_hry, h.odehrano
            FROM hra AS h
            JOIN uzivatel AS u ON u.id = h.uzivatel_id
            ORDER BY h.score DESC, h.odehrano DESC
            LIMIT 20
            """
        )
        return cursor.fetchall()
    finally:
        connection.close()


def save_game(user_id: int, score: int, duration: int) -> None:
    """Uloží skóre uživatele do tabulky hra."""
    connection = connect_to_database()
    try:
        connection.execute(
            """
            INSERT INTO hra (uzivatel_id, score, delka_hry)
            VALUES (?, ?, ?)
            """,
            (user_id, score, duration),
        )
        connection.commit()
    finally:
        connection.close()
