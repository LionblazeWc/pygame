import pygame
import random
import math

pygame.init()
WIDTH, HEIGHT = 1280, 800
WIN = pygame.display.set_mode((WIDTH, HEIGHT), pygame.NOFRAME)
pygame.display.set_caption("Swipe Snake 🐍")

# Colors
BG = (30, 30, 30)
SNAKE_COLOR = (0, 200, 0)
TEXT_COLOR = (255, 255, 255)
BORDER_COLOR = (200, 200, 200)

# Fruit types with effects
FRUITS = [
    {"name": "apple", "color": (255, 0, 0), "length": 10, "score": 1},
    {"name": "banana", "color": (255, 255, 0), "length": 15, "score": 2},
    {"name": "grape", "color": (160, 32, 240), "length": 8, "score": 1},
    {"name": "orange", "color": (255, 165, 0), "length": 12, "score": 2},
    {"name": "kiwi", "color": (110, 80, 50), "length": 20, "score": 3},
    {"name": "pineapple", "color": (255, 215, 0), "length": 25, "score": 4},
    {"name": "cherry", "color": (220, 20, 60), "length": 18, "score": 3}
]

# Fonts
FONT = pygame.font.Font(None, 40)
BIG_FONT = pygame.font.Font(None, 80)

# Snake settings
snake_radius = 12
snake_speed = 5
snake = [(WIDTH // 2, HEIGHT // 2)]
direction = (1, 0)
length = 1

# Fruit
fruit_radius = 10
current_fruit = random.choice(FRUITS)
fruit_pos = (random.randint(100, WIDTH - 100), random.randint(100, HEIGHT - 100))

# Game state
score = 0
game_over = False
clock = pygame.time.Clock()
swipe_start = None

def draw_snake():
    for segment in snake:
        pygame.draw.circle(WIN, SNAKE_COLOR, segment, snake_radius)

def draw_fruit():
    pygame.draw.circle(WIN, current_fruit["color"], fruit_pos, fruit_radius)

def draw_boundaries():
    pygame.draw.rect(WIN, BORDER_COLOR, (0, 0, WIDTH, HEIGHT), 5)

def show_text(text, size, y_offset=0):
    font = BIG_FONT if size == "big" else FONT
    render = font.render(text, True, TEXT_COLOR)
    WIN.blit(render, (WIDTH // 2 - render.get_width() // 2, HEIGHT // 2 - render.get_height() // 2 + y_offset))

def detect_swipe(start, end):
    dx = end[0] - start[0]
    dy = end[1] - start[1]
    if abs(dx) > abs(dy):
        return (1, 0) if dx > 0 else (-1, 0)
    else:
        return (0, 1) if dy > 0 else (0, -1)

# Main loop
run = True
while run:
    clock.tick(60)
    WIN.fill(BG)
    draw_boundaries()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            swipe_start = event.pos
        elif event.type == pygame.MOUSEBUTTONUP and swipe_start and not game_over:
            swipe_end = event.pos
            direction = detect_swipe(swipe_start, swipe_end)
            swipe_start = None

    if not game_over:
        # Move snake
        head_x = snake[-1][0] + direction[0] * snake_speed
        head_y = snake[-1][1] + direction[1] * snake_speed
        new_head = (head_x, head_y)
        snake.append(new_head)

        if len(snake) > length:
            snake.pop(0)

        # Eat fruit
        if math.hypot(new_head[0] - fruit_pos[0], new_head[1] - fruit_pos[1]) < snake_radius + fruit_radius:
            length += current_fruit["length"]
            score += current_fruit["score"]
            current_fruit = random.choice(FRUITS)
            fruit_pos = (random.randint(100, WIDTH - 100), random.randint(100, HEIGHT - 100))

        # Collision with self
        for segment in snake[:-20]:
            if math.hypot(new_head[0] - segment[0], new_head[1] - segment[1]) < snake_radius:
                game_over = True

        # Collision with wall
        if not (snake_radius < head_x < WIDTH - snake_radius and snake_radius < head_y < HEIGHT - snake_radius):
            game_over = True

        draw_snake()
        draw_fruit()

        score_text = FONT.render(f"Score: {score}", True, TEXT_COLOR)
        WIN.blit(score_text, (20, 20))
    else:
        show_text("Game Over", "big", -40)
        show_text(f"Score: {score}", "small", 40)

    pygame.display.update()

pygame.quit()