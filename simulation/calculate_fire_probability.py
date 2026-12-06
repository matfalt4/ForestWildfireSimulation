from .simulation import BURNING
from .wind import wind_probability


def calculate_fire_probability(
        terrain, row, col, p, wind_direction, wind_stregth
):
    rows, cols = terrain.shape
    no_ignition = 1.0

    for dr in range(-1,2):
        for dc in range(-1,2):

            if dr == 0 and dc == 0:
                continue

            nr = row+dr 
            nc = col+dc 

            if 0 <= nr < rows and 0 <= nc < cols:

                if terrain[nr, nc] == BURNING:
                    probability = wind_probability(
                        p, -dr, -dc, wind_direction, wind_stregth
                    )

                    no_ignition *= 1-probability

        return 1 - no_ignition
