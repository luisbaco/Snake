# game.py

import pygame
from snake import Snake
from food import Food
from constants import *


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.snake = Snake()
        self.food = Food(self.snake.body)
        self.score = 0
        self.font = pygame.font.SysFont(None, 36)

    def draw_walls(self):
        pygame.draw.rect(self.screen, WHITE, (0, 0, SCREEN_WIDTH, CELL_SIZE))  # top
        pygame.draw.rect(self.screen, WHITE, (0, SCREEN_HEIGHT - CELL_SIZE, SCREEN_WIDTH, CELL_SIZE))  # bottom
        pygame.draw.rect(self.screen, WHITE, (0, 0, CELL_SIZE, SCREEN_HEIGHT))  # left
        pygame.draw.rect(self.screen, WHITE, (SCREEN_WIDTH - CELL_SIZE, 0, CELL_SIZE, SCREEN_HEIGHT))  # right

    def draw_score(self):
        text = self.font.render(f"Score: {self.score}", True, BLACK, WHITE)
        text_rect = text.get_rect()
        text_rect.topleft = (CELL_SIZE + 10, 5)
        self.screen.blit(text, text_rect)

    def update(self):
        self.snake.move()

        # Colisión con paredes
        head_x, head_y = self.snake.body[0]
        if (head_x <= 0 or head_y <= 0 or
                head_x >= (SCREEN_WIDTH // CELL_SIZE) - 1 or
                head_y >= (SCREEN_HEIGHT // CELL_SIZE) - 1):
            return False

        # Colisión consigo misma
        if self.snake.check_collision():
            return False

        # Comer comida (debe ir después de colisión)
        if self.snake.body[0] == self.food.position:
            self.snake.grow()
            self.food = Food(self.snake.body)
            self.score += 1

        return True

    def render(self):
        self.screen.fill(BLACK)
        self.draw_walls()
        self.snake.draw(self.screen)
        self.food.draw(self.screen)
        self.draw_score()
        pygame.display.flip()

    def run(self):
        while True:
            game_running = True
            self.snake = Snake()
            self.food = Food(self.snake.body)
            self.score = 0

            while game_running:
                self.clock.tick(FPS)
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        return
                    elif event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_UP:
                            self.snake.change_direction((0, -1))
                        elif event.key == pygame.K_DOWN:
                            self.snake.change_direction((0, 1))
                        elif event.key == pygame.K_LEFT:
                            self.snake.change_direction((-1, 0))
                        elif event.key == pygame.K_RIGHT:
                            self.snake.change_direction((1, 0))

                if not self.update():
                    game_running = False
                self.render()

            self.show_game_over()

    def show_game_over(self):
        game_over_font = pygame.font.SysFont(None, 48)
        message = game_over_font.render("Game Over - Pulsa cualquier tecla", True, WHITE)
        rect = message.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))

        self.screen.blit(message, rect)
        pygame.display.flip()

        # Esperar hasta que se pulse una tecla
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                elif event.type == pygame.KEYDOWN:
                    waiting = False
