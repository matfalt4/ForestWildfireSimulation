import pygame
import numpy as np

from simulation.simulation import SOIL, TREE, WATER, BURNING, BURNT


COLORS = {
    SOIL: (139,90,43),
    TREE: (34,139,34),
    WATER: (30, 144, 255),
    BURNING: (255, 69, 0),
    BURNT: (30, 30, 30)
}


def draw_terrain(screen:pygame.display,terrain:np.ndarray,cell_size:int)->None:

    rows,cols = terrain.shape

    for row in range(rows):
        for col in range(cols):

            state = terrain[row,col]
            color = COLORS[state]

            x = col*cell_size
            y = row*cell_size

            pygame.draw.rect(
                screen,
                color,
                (x,y,cell_size,cell_size)
            )

