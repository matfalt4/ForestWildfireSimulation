import numpy as np

from .simulation import TREE, BURNING, BURNT
from .calculate_fire_probability import calculate_fire_probability


def new_generation(terrain,p,wind_direction,wind_strength,moisture):

    rows,cols = terrain.shape 
    new_terrain = terrain.copy()

    for row in range(rows):
        for col in range(cols):

            state = terrain[row,col]

            if state == TREE:
                probability = calculate_fire_probability(
                    terrain, row, col, p, wind_direction, wind_strength
                )

                probability *= 1 - moisture[row,col]

                if np.random.random() < probability:
                    new_terrain[row,col] = BURNING

            elif state == BURNING:
                new_terrain[row,col] = BURNT

    return new_terrain

