import colors
import pygame
import math
import random

WIDTH = 800
HEIGHT = 600


class Paddle:
    def __init__(self):
        self.color = colors.WHITE
        self.width = 120
        self.height = 15
        self.speed = 7
        self.x = (WIDTH - self.width) // 2
        self.y = 550

        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

    def reset(self):
        self.speed = 7
        self.x = (WIDTH - self.width) // 2
        self.y = 550
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

    def move(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed

        # Keep paddle inside the window
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > WIDTH:
            self.rect.right = WIDTH

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)


class Ball:
    def __init__(self):
        self.radius = 10
        self.x = WIDTH // 2
        self.y = 530
        self.speed = 6
        self.speed_x = 0
        self.speed_y = 0
        self.color = colors.WHITE

        self.launched = False

    def move(self, paddle, wall_sound, paddle_sound):
        if not self.launched:
            self.x = paddle.rect.centerx
            self.y = paddle.rect.top - self.radius
            return
        # Move
        self.x += self.speed_x
        self.y += self.speed_y

        # Bounce off walls
        if self.x - self.radius <= 0:
            self.x = self.radius
            self.speed_x *= -1
            wall_sound.play()

        if self.x + self.radius >= WIDTH:
            self.x = WIDTH - self.radius
            self.speed_x *= -1
            wall_sound.play()

        if self.y - self.radius <= 0:
            self.y = self.radius
            self.speed_y *= -1
            wall_sound.play()

        ball_rect = pygame.Rect(
            self.x - self.radius, self.y - self.radius, self.radius * 2, self.radius * 2
        )
        if ball_rect.colliderect(paddle.rect) and self.speed_y > 0:
            paddle_sound.play()
            self.y = paddle.rect.top - self.radius
            hit_position = (self.x - paddle.rect.centerx) / (paddle.width / 2)
            hit_position = max(-1, min(1, hit_position))
            max_angle = math.radians(60)
            angle = hit_position * max_angle
            self.speed_x = self.speed * math.sin(angle)
            self.speed_y = -self.speed * math.cos(angle)

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)

    def launch(self):
        self.launched = True
        self.speed_x = 0
        self.speed_y = -self.speed

    def is_out_of_bounds(self):
        return self.y - self.radius > HEIGHT

    def reset(self, paddle):
        self.x = paddle.rect.centerx
        self.y = paddle.rect.top - self.radius
        self.speed = 6
        self.speed_x = 0
        self.speed_y = 0
        self.launched = False


class Brick:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = random.choice(colors.color_list)
        self.rect = pygame.Rect(x, y, width, height)

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
