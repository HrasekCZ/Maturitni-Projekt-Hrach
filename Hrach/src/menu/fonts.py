from pathlib import Path

import pygame

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
FONT_PATH = ASSETS_DIR / "fonts" / "slkscr.ttf"


def load_font(size: int) -> pygame.font.Font:
    """Načte společný font aplikace."""
    return pygame.font.Font(str(FONT_PATH), size)