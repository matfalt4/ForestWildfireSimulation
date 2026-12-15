import numpy as np

from .simulation import TREE, BURNING, BURNT


def reset_simulation(board:np.ndarray)->None:

    rows,cols = board.shape

    for row in range(rows):
        for col in range(cols):

            if board[row,col] == BURNING or board[row,col] == BURNT:
                board[row,col] = TREE

