import pygame


def draw_control_panel(screen,terrain_width,p_width,p_height):

    pygame.draw.rect(
        screen,
        (45,45,45),
        (terrain_width, 0, p_width, p_height)
    )


