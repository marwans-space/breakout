import colors
import pygame

WIDTH = 800


class Paddle:
    def __init__(self):
        self.color = colors.WHITE
        self.width = 120
        self.height = 15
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
        self.speed_x = 4
        self.speed_y = -5
        self.color = colors.WHITE

    def move(self, paddle):
        # Move
        self.x += self.speed_x
        self.y += self.speed_y

        # Bounce off walls
        if self.x - self.radius <= 0:
            self.x = self.radius
            self.speed_x *= -1

        if self.x + self.radius >= WIDTH:
            self.x = WIDTH - self.radius
            self.speed_x *= -1

        if self.y - self.radius <= 0:
            self.y = self.radius
            self.speed_y *= -1

        ball_rect = pygame.Rect(
            self.x - self.radius, self.y - self.radius, self.radius * 2, self.radius * 2
        )
        if ball_rect.colliderect(paddle.rect) and self.speed_y > 0:
            self.y = paddle.rect.top - self.radius
            hit_position = (self.x - paddle.rect.centerx) / (paddle.width / 2)
            self.speed_x = hit_position * 5
            self.speed_y = -5

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)


class Brick:
    pass
