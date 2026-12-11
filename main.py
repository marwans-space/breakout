import pygame

from classes import Ball, Brick, Paddle
from colors import BLACK, WHITE
from pathlib import Path

# Init
pygame.init()

pygame.mixer.init()
sound_dir = Path(__file__).parent / "sounds"
sounds = {
    "brick_break": pygame.mixer.Sound(str(sound_dir / "brick_break.ogg")),
    "paddle_hit": pygame.mixer.Sound(str(sound_dir / "paddle_hit.ogg")),
    "wall_bounce": pygame.mixer.Sound(str(sound_dir / "wall_bounce.ogg")),
    "start": pygame.mixer.Sound(str(sound_dir / "start.ogg")),
    "game_over": pygame.mixer.Sound(str(sound_dir / "game_over.ogg")),
    "victory": pygame.mixer.Sound(str(sound_dir / "victory.ogg")),
}

# WINDOW DIMENSIONS
WIDTH = 800
HEIGHT = 600
# CREATE WINDOW
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("BREAKOUT!!!")

paddle = Paddle()
ball = Ball()


bricks = []


def create_bricks(columns):
    columns = min(columns, MAX_COLUMNS)
    rows = 5
    spacing = 2

    brick_width = (WIDTH - (2 * spacing) - ((columns - 1) * spacing)) // columns
    brick_height = 18
    start_y = 50
    for row in range(rows):
        for column in range(columns):
            x = spacing + column * (brick_width + spacing)
            y = start_y + row * (brick_height + spacing)
            bricks.append(Brick(x, y, brick_width, brick_height))


ball.y = paddle.rect.top - ball.radius
next_speed_score = 15

score = 0
high_score = 0
font = pygame.font.Font(None, 32)
columns = 2
game_over = False
MAX_COLUMNS = 128
game_started = False
victory = False
create_bricks(columns)
# Game loop
running = True
clock = pygame.time.Clock()
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if game_over or victory:
                next_speed_score = 15
                columns = 2
                paddle.reset()
                ball.reset(paddle)
                score = 0
                bricks.clear()
                create_bricks(columns)
                game_over = False
                victory = False
                game_started = True
                ball.launch()
                sounds["start"].play()
            elif not game_started:
                game_started = True
                ball.launch()
                sounds["start"].play()

    screen.fill(BLACK)
    if game_started and not game_over and not victory:

        paddle.move()
        ball.move(paddle, sounds["wall_bounce"], sounds["paddle_hit"])
        ball_rect = pygame.Rect(
            ball.x - ball.radius, ball.y - ball.radius, 2 * ball.radius, 2 * ball.radius
        )
        for brick in bricks[:]:
            if ball_rect.colliderect(brick.rect):
                ball.speed_y *= -1
                bricks.remove(brick)
                sounds["brick_break"].play()
                score += 1
                if score > high_score:
                    high_score = score
                if score >= next_speed_score:
                    old_speed = ball.speed
                    ball.speed += 2
                    if ball.launched:
                        scale = ball.speed / old_speed
                        ball.speed_x *= scale
                        ball.speed_y *= scale
                    paddle.speed += 1
                    next_speed_score += 15
                break
        if not bricks:
            if columns >= MAX_COLUMNS:
                victory = True
                sounds["victory"].play()
            else:
                columns *= 2
                create_bricks(columns)
        if ball.y - ball.radius > paddle.rect.bottom:
            game_over = True
            sounds["game_over"].play()
            ball.reset(paddle)
    if game_over:
        messages = [
            ("GAME OVER", 220),
            (f"SCORE: {score}", 280),
            (f"HIGH: {high_score}", 330),
            ("PRESS SPACEBAR TO RESTART", 400),
        ]
        for message, y in messages:
            text = font.render(message, True, WHITE)
            screen.blit(text, text.get_rect(center=(WIDTH // 2, y)))
    elif victory:
        messages = [
            ("VICTORY!", 220),
            (f"SCORE: {score}", 280),
            (f"HIGH: {high_score}", 330),
            ("PRESS SPACEBAR TO RESTART", 400),
        ]
        for message, y in messages:
            text = font.render(message, True, WHITE)
            screen.blit(text, text.get_rect(center=(WIDTH // 2, y)))
    else:
        paddle.draw(screen)
        ball.draw(screen)
        for brick in bricks:
            brick.draw(screen)
        score_text = font.render(f"SCORE: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))
        high_score_text = font.render(f"HIGH: {high_score}", True, WHITE)
        high_score_x = WIDTH - high_score_text.get_width() - 10
        screen.blit(high_score_text, (high_score_x, 10))
    if not game_started:
        start_text = font.render("PRESS SPACEBAR TO START", True, WHITE)
        screen.blit(start_text, start_text.get_rect(center=(WIDTH // 2, HEIGHT // 2)))
    pygame.display.flip()

    # Limit FPS
    clock.tick(60)

# Close game
pygame.quit()
