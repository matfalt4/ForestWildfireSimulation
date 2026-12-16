import numpy as np

from .simulation import TREE, BURNING, BURNT


def get_statistics(terrain):

    trees = np.count_nonzero(terrain == TREE)
    burning = np.count_nonzero(terrain == BURNING)
    burnt = np.count_nonzero(terrain == BURNT)

    return trees,burning,burnt 

