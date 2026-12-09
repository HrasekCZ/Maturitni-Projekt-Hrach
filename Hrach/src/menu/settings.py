import pygame

from menu.fonts import load_font
from menu.menu import Menu


def draw_settings(
    screen: pygame.Surface,
    menu: Menu,
    font: pygame.font.Font,
    durations: list[int],
    duration_index: int,
    left_rect: pygame.Rect,
    right_rect: pygame.Rect,
    fullscreen_rect: pygame.Rect,
    fullscreen_button: pygame.Surface,
    check_yes: pygame.Surface,
    check_no: pygame.Surface,
    fullscreen: bool,
    left_arrow: pygame.Surface,
    right_arrow: pygame.Surface,
) -> None:
    """Vykreslí nastavení délky hry a režimu celé obrazovky."""
    screen.blit(menu.bg, (0, 0))
    title = font.render("Nastaveni", True, (0, 0, 0))
    duration_text = load_font(20).render(
        f"Delka hry: {durations[duration_index]} s",
        True,
        (0, 0, 0),
    )
    back_text = font.render("ESC = zpet do menu", True, (0, 0, 0))
    screen.blit(fullscreen_button, fullscreen_rect)
    checkmark = check_yes if fullscreen else check_no
    screen.blit(
        checkmark,
        checkmark.get_rect(topleft=(fullscreen_rect.right + 20, 220)),
    )

    title_rect = title.get_rect(center=(400, 145))
    gap_center_x = (left_rect.right + right_rect.left) // 2
    duration_rect = duration_text.get_rect(
        center=(gap_center_x, left_rect.centery)
    )

    screen.blit(title, title_rect)
    screen.blit(duration_text, duration_rect)
    screen.blit(left_arrow, left_rect)
    screen.blit(right_arrow, right_rect)
    screen.blit(back_text, (260, 490))
