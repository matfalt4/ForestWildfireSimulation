import numpy as np

from .simulation import TREE, BURNING, BURNT
from .calculate_fire_probability import calculate_fire_probability


def new_generation(terrain,p,wind_direction,wind_strength,moisture):

   rows,cols = terrain.shape 
    new_terrain = terrain.copy()

    for row in range(rows):
        for col in range(cols):

   return new_terrain
