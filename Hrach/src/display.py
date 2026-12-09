import pygame


def get_screen_layout(display: pygame.Surface) -> tuple[float, int, int, tuple[int, int]]:
    """Vrátí měřítko a umístění obrazu 800x600 na displeji."""
    display_width, display_height = display.get_size()
    scale = min(display_width / 800, display_height / 600)
    width = int(800 * scale)
    height = int(600 * scale)
    left = (display_width - width) // 2
    top = (display_height - height) // 2
    return scale, left, top, (width, height)


def map_mouse_position(
    position: tuple[int, int],
    display: pygame.Surface,
) -> tuple[int, int]:
    """Převede pozici myši z displeje na herní plochu 800x600."""
    scale, left, top, _ = get_screen_layout(display)
    return int((position[0] - left) / scale), int((position[1] - top) / scale)


def set_display_mode(fullscreen: bool) -> pygame.Surface:
    """Nastaví okno 800x600 nebo fullscreen podle rozlišení monitoru."""
    if fullscreen:
        return pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    return pygame.display.set_mode((800, 600))
