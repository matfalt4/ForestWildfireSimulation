import numpy as np 


SOIL = 0
TREE = 1
BURNING = 2
BURNT = 3
WATER = 4

def generate_forest(rows,cols,tree_density,water_density):

    forest = np.random.choice(
        [SOIL,TREE,WATER],
        size=(rows,cols),
        p=[1-tree_density-water_density,
           tree_density,
           water_density]
    )

    return forest

#***************Forest_V2_FOR_EXCERCISE_PURPOSES***************

def generate_forest_v_2(board,tree_density,water_density):

    rows,cols = board.shape

    forest = np.random.choice(
        [SOIL,TREE,WATER],
        size=(rows,cols),
        p=[1-tree_density-water_density,
            tree_density,
            water_density]
    )

    return forest

