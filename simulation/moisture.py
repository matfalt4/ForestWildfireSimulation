import numpy as np


def generate_moisture(terrain):

    rows,cols = terrain.shape

    return np.random.uniform(0,1,(rows,cols))
