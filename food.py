# food.py

import random
import pygame
from constants import CELL_SIZE, ORANGE, SCREEN_WIDTH, SCREEN_HEIGHT


class Food:
    def __init__(self, snake_body):
        self.position = self.random_position(snake_body)

    def random_position(self, snake_body):
        cols = SCREEN_WIDTH // CELL_SIZE
        rows = SCREEN_HEIGHT // CELL_SIZE
        while True:
            pos = (random.randint(1, cols - 2), random.randint(1, rows - 2))
            if pos not in snake_body:
                return pos

    def draw(self, surface):
        rect = pygame.Rect(self.position[0] * CELL_SIZE, self.position[1] * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(surface, ORANGE, rect)
