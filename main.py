import pygame

# Init
pygame.init()

# WINDOW DIMENSIONS
WIDTH = 800
HEIGHT = 600

# CREATE WINDOW
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("BREAKOUT!!!")

# Game loop
running = True
clock = pygame.time.Clock()
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    # Background Color
    screen.fill((0, 0, 0))

    # Update display
    pygame.display.flip()

    # Limit FPS
    clock.tick(60)

# Close game
pygame.quit()
