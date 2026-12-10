from threading import Lock
from typing import NamedTuple


class CurrentPlayer(NamedTuple):
    user_id: int
    name: str


_current_player: CurrentPlayer | None = None
_lock = Lock()


def set_current_player(user_id: int, name: str) -> None:
    """Nastaví hráče přihlášeného přes web."""
    global _current_player

    with _lock:
        _current_player = CurrentPlayer(user_id, name)


def get_current_player() -> CurrentPlayer | None:
    """Vrátí aktuálně přihlášeného hráče."""
    with _lock:
        return _current_player


def clear_current_player() -> None:
    """Odhlásí aktuálního hráče."""
    global _current_player

    with _lock:
        _current_player = None
