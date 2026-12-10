from pathlib import Path
import random

import pygame

from menu.fonts import load_font

ASSETS_DIR = Path(__file__).parent.parent / "assets"
FRAME_DURATION = 400


def create_game(screen: pygame.Surface) -> dict:
    """Připraví obrázky, díry a proměnné pro jednu hru."""
    images = {
        "background": pygame.image.load(ASSETS_DIR / "mainmenu.png").convert(),
        "hole": pygame.image.load(ASSETS_DIR / "mole_hole.png").convert_alpha(),
        "normal": [
            pygame.image.load(ASSETS_DIR / "mole.png").convert_alpha(),
            pygame.image.load(ASSETS_DIR / "mole_2.png").convert_alpha(),
            pygame.image.load(ASSETS_DIR / "mole3.png").convert_alpha(),
        ],
        "angry": [
            pygame.image.load(ASSETS_DIR / "angry_mole.png").convert_alpha(),
            pygame.image.load(ASSETS_DIR / "angry_mole2.png").convert_alpha(),
            pygame.image.load(ASSETS_DIR / "angry_mole3.png").convert_alpha(),
        ],
        "hammer": pygame.image.load(ASSETS_DIR / "hammer.png").convert_alpha(),
        "hammer_hit": pygame.image.load(ASSETS_DIR / "hammer2.png").convert_alpha(),
    }

    holes = []
    for row in range(3):
        for column in range(3):
            holes.append(pygame.Rect(190 + column * 150, 250 + row * 80, 80, 60))

    return {
        "screen": screen,
        "images": images,
        "holes": holes,
        "font": load_font(36),
        "score": 0,
        "duration": 30,
        "started_at": 0,
        "next_spawn": 0,
        "active_hole": -1,
        "frames": [],
        "frame_index": 0,
        "frame_started_at": 0,
        "clicked": False,
        "over": False,
        "user_id": None,
        "saved": False,
    }


def start_game(
    game: dict,
    duration: int,
    user_id: int | None = None,
) -> None:
    """Vynuluje skóre a spustí časovač nové hry."""
    now = pygame.time.get_ticks()
    game["score"] = 0
    game["duration"] = duration
    game["started_at"] = now
    game["next_spawn"] = now + 900
    game["active_hole"] = -1
    game["frames"] = []
    game["over"] = False
    game["user_id"] = user_id
    game["saved"] = False


def handle_game_event(game: dict, event: pygame.event.Event) -> None:
    """Započítá kliknutí na právě viditelného krtka."""
    if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
        return

    hole_index = game["active_hole"]
    if hole_index == -1 or game["clicked"] or game["frame_index"] >= 2:
        return

    if game["holes"][hole_index].collidepoint(event.pos):
        game["score"] += 1
        game["clicked"] = True
        game["frames"] = game["images"]["angry"]
        game["frame_index"] = 0
        game["frame_started_at"] = pygame.time.get_ticks()


def update_game(game: dict) -> None:
    """Aktualizuje čas hry, objevování krtka a jeho animaci."""
    now = pygame.time.get_ticks()

    if now - game["started_at"] >= game["duration"] * 1000:
        game["over"] = True
        game["active_hole"] = -1
        return

    if game["active_hole"] == -1:
        if now >= game["next_spawn"]:
            game["active_hole"] = random.randrange(len(game["holes"]))
            game["frames"] = game["images"]["normal"]
            game["frame_index"] = 0
            game["frame_started_at"] = now
            game["clicked"] = False
        return

    if now - game["frame_started_at"] >= FRAME_DURATION:
        game["frame_index"] += 1
        game["frame_started_at"] = now

        if game["frame_index"] >= len(game["frames"]):
            game["active_hole"] = -1
            game["next_spawn"] = now + random.randint(250, 700)


def draw_game(game: dict) -> None:
    """Vykreslí herní pole, skóre a případný konec hry."""
    screen = game["screen"]
    images = game["images"]
    font = game["font"]
    now = pygame.time.get_ticks()

    screen.blit(images["background"], (0, 0))

    for hole in game["holes"]:
        screen.blit(images["hole"], hole)

    if game["active_hole"] != -1:
        hole = game["holes"][game["active_hole"]]
        frame = game["frames"][game["frame_index"]]
        screen.blit(frame, hole)

    seconds_left = max(
        0, game["duration"] - (now - game["started_at"]) // 1000
    )
    score_text = font.render(f"Skóre: {game['score']}", True, (0, 0, 0))
    time_text = font.render(f"Čas: {seconds_left}", True, (0, 0, 0))
    screen.blit(score_text, (25, 20))
    screen.blit(time_text, (650, 20))

    if game["over"]:
        end_text = font.render(
            f"Konec hry! Skóre: {game['score']}  (ESC = menu)",
            True,
            (0, 0, 0),
        )
        screen.blit(end_text, (180, 520))

