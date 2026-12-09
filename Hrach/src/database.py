import os

import mysql.connector


def connect_to_database():
    """Připojí se k databázi whack_a_mole podle proměnných prostředí."""
    user = os.environ.get("DB_USER")
    password = os.environ.get("DB_PASSWORD")
    if user is None or password is None:
        raise RuntimeError(
            "Nastav proměnné prostředí DB_USER a DB_PASSWORD."
        )

    return mysql.connector.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        user=user,
        password=password,
        database=os.environ.get("DB_NAME", "whack_a_mole"),
    )


def create_user(name: str, password_hash: str) -> bool:
    """Uloží nového uživatele; při již obsazeném jménu vrátí False."""
    connection = connect_to_database()
    try:
        cursor = connection.cursor()
        try:
            cursor.execute(
                "INSERT INTO uzivatel (jmeno, heslo_hash) VALUES (%s, %s)",
                (name, password_hash),
            )
            connection.commit()
            return True
        except mysql.connector.IntegrityError as error:
            connection.rollback()
            if error.errno == 1062:
                return False
            raise
        finally:
            cursor.close()
    finally:
        connection.close()


def get_user_by_name(name: str):
    """Vrátí ID, jméno a hash hesla uživatele, nebo None."""
    connection = connect_to_database()
    try:
        cursor = connection.cursor()
        try:
            cursor.execute(
                "SELECT id, jmeno, heslo_hash FROM uzivatel WHERE jmeno = %s",
                (name,),
            )
            return cursor.fetchone()
        finally:
            cursor.close()
    finally:
        connection.close()


def get_top_scores():
    """Načte dvacet nejlepších her včetně jména hráče."""
    connection = connect_to_database()
    try:
        cursor = connection.cursor()
        try:
            cursor.execute(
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
            cursor.close()
    finally:
        connection.close()


def save_game(user_id: int, score: int, duration: int) -> None:
    """Uloží skóre uživatele do tabulky hra."""
    connection = connect_to_database()
    try:
        cursor = connection.cursor()
        try:
            cursor.execute(
                """
                INSERT INTO hra (uzivatel_id, score, delka_hry)
                VALUES (%s, %s, %s)
                """,
                (user_id, score, duration),
            )
            connection.commit()
        finally:
            cursor.close()
    finally:
        connection.close()
