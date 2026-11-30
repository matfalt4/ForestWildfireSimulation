import pygame


def draw_button(screen, button, font, text):

    button = pygame.draw.rect(screen,(90,90,90),button)

    label = font.render(text, True, (255,255,255))

    label_rect = label.get_rect(center=button.center)

    screen.blit(label, label_rect)

