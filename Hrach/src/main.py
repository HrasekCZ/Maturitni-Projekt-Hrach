from threading import Thread

import pygame

from current_player import get_current_player
from database import save_game
from display import get_screen_layout, map_mouse_position, set_display_mode
from game.game import (
    create_game,
    draw_game,
    handle_game_event,
    start_game,
    update_game,
)
from menu.menu import ASSETS_DIR, Menu
from menu.settings import draw_settings
from menu.fonts import load_font


def start_selected_game(game: dict, duration: int) -> None:
    """Spustí hru pro aktuálně přihlášeného hráče."""
    current_player = get_current_player()
    user_id = current_player.user_id if current_player else None
    start_game(game, duration, user_id)


def save_finished_game(game: dict) -> None:
    """Jednou uloží skóre skončené hry přihlášeného hráče."""
    if not game["over"] or game["saved"]:
        return

    if game["user_id"] is not None:
        save_game(game["user_id"], game["score"], game["duration"])

    game["saved"] = True


def run_web_server() -> None:
    """Spustí Flask server bez reloaderu, aby běžel vedle hry."""
    from web_app import app

    app.run(debug=False, use_reloader=False)


def run_game() -> None:
    """Spustí okno, obsluhuje obrazovky a po ukončení vypne Pygame."""
    pygame.init()
    fullscreen = True
    display = set_display_mode(fullscreen)
    screen = pygame.Surface((800, 600))
    pygame.display.set_caption("Whack a Mole")
    clock = pygame.time.Clock()
    menu = Menu(screen)
    game = create_game(screen)
    scene = "menu"
    game_durations = [20, 30, 45]
    duration_index = 1
    settings_font = load_font(42)
    left_rect = pygame.Rect(240, 330, 60, 60)
    right_rect = pygame.Rect(535, 330, 60, 60)
    fullscreen_button = pygame.image.load(
        ASSETS_DIR / "fullscreen_button.png"
    ).convert_alpha()
    check_yes = pygame.image.load(
        ASSETS_DIR / "check_yes.png"
    ).convert_alpha()
    check_no = pygame.image.load(
        ASSETS_DIR / "check_no.png"
    ).convert_alpha()
    left_arrow = pygame.transform.scale(
        pygame.image.load(ASSETS_DIR / "arrow.png").convert_alpha(),
        (60, 60),
    )
    right_arrow = pygame.transform.rotate(left_arrow, 180)
    fullscreen_rect = fullscreen_button.get_rect(topleft=(180, 220))
    checkmark_rect = check_yes.get_rect(topleft=(fullscreen_rect.right + 20, 220))
    hammer_until = 0
    running = True
    pygame.mouse.set_visible(False)

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                hammer_until = pygame.time.get_ticks() + 150
                mouse_position = map_mouse_position(event.pos, display)

                if scene == "settings" and (
                    fullscreen_rect.collidepoint(mouse_position)
                    or checkmark_rect.collidepoint(mouse_position)
                ):
                    fullscreen = not fullscreen
                    display = set_display_mode(fullscreen)
                    continue

                event = pygame.event.Event(
                    event.type,
                    button=event.button,
                    pos=mouse_position,
                )

                if scene == "menu":
                    action = menu.handle_event(event)
                    if action == "start":
                        start_selected_game(
                            game,
                            game_durations[duration_index],
                        )
                        scene = "game"
                    elif action == "settings":
                        scene = "settings"
                    elif action == "exit":
                        running = False
                elif scene == "settings":
                    if left_rect.collidepoint(event.pos):
                        duration_index = (
                            duration_index - 1
                        ) % len(game_durations)
                    elif right_rect.collidepoint(event.pos):
                        duration_index = (
                            duration_index + 1
                        ) % len(game_durations)
                elif scene == "game":
                    handle_game_event(game, event)

            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                if scene == "menu":
                    running = False
                else:
                    scene = "menu"

            elif scene == "menu":
                action = menu.handle_event(event)
                if action == "start":
                    start_selected_game(
                        game,
                        game_durations[duration_index],
                    )
                    scene = "game"
                elif action == "settings":
                    scene = "settings"
                elif action == "exit":
                    running = False

            elif scene == "settings":
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT:
                        duration_index = (
                            duration_index - 1
                        ) % len(game_durations)
                    elif event.key == pygame.K_RIGHT:
                        duration_index = (
                            duration_index + 1
                        ) % len(game_durations)

            elif scene == "game":
                handle_game_event(game, event)

        if scene == "menu":
            menu.update()
            menu.draw()
        elif scene == "settings":
            draw_settings(
                screen,
                menu,
                settings_font,
                game_durations,
                duration_index,
                left_rect,
                right_rect,
                fullscreen_rect,
                fullscreen_button,
                check_yes,
                check_no,
                fullscreen,
                left_arrow,
                right_arrow,
            )
        elif scene == "game":
            update_game(game)
            draw_game(game)
            save_finished_game(game)

        mouse_position = map_mouse_position(pygame.mouse.get_pos(), display)
        hammer = (
            game["images"]["hammer_hit"]
            if pygame.time.get_ticks() < hammer_until
            else game["images"]["hammer"]
        )
        screen.blit(hammer, hammer.get_rect(center=mouse_position))

        display.fill((0, 0, 0))
        _, left, top, output_size = get_screen_layout(display)
        scaled_screen = pygame.transform.smoothscale(screen, output_size)
        display.blit(scaled_screen, (left, top))
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    web_server = Thread(target=run_web_server, daemon=True)
    web_server.start()
    run_game()
