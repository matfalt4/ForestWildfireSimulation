import pygame 
import numpy as np

from simulation.simulation import generate_forest


pygame.init()

CELL_SIZE = 10
ROWS = 100
COLS = 130
WIDTH = COLS*CELL_SIZE
HEIGHT = ROWS*CELL_SIZE

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Forest Wildfire Simulation")

pygame.quit()
