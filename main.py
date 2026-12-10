import pygame

from classes import Ball, Paddle
from colors import BLACK

# Init
pygame.init()

# WINDOW DIMENSIONS
WIDTH = 800
HEIGHT = 600

# CREATE WINDOW
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("BREAKOUT!!!")
# Create paddle
paddle = Paddle()
ball = Ball()
# Game loop
running = True
clock = pygame.time.Clock()
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BLACK)

    paddle.move()
    ball.move(paddle)
    paddle.draw(screen)
    ball.draw(screen)

    pygame.display.flip()

    # Limit FPS
    clock.tick(60)

# Close game
pygame.quit()
