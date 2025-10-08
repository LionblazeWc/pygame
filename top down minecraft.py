import pygame
import sys

pygame.init()
WIDTH, HEIGHT = 800, 600
TILE_SIZE = 40
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# Colors
GRASS = (34, 139, 34)
DIRT = (139, 69, 19)
SKY = (135, 206, 235)
PLAYER_COLOR = (255, 0, 0)
BUTTON_COLOR = (200, 200, 200)
TEXT_COLOR = (0, 0, 0)

# World grid
cols = WIDTH // TILE_SIZE
rows = HEIGHT // TILE_SIZE
world = [[0 for _ in range(cols)] for _ in range(rows)]

# Player
player_x, player_y = cols // 2, rows // 2

# Font
font = pygame.font.SysFont(None, 24)

# Button layout
buttons = {
    "up": pygame.Rect(700, 450, 50, 50),
    "down": pygame.Rect(700, 550, 50, 50),
    "left": pygame.Rect(650, 500, 50, 50),
    "right": pygame.Rect(750, 500, 50, 50),
    "grass": pygame.Rect(50, 500, 80, 40),
    "dirt": pygame.Rect(150, 500, 80, 40),
    "clear": pygame.Rect(250, 500, 80, 40),
}

def draw_world():
    for y in range(rows):
        for x in range(cols):
            rect = pygame.Rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE)
            if world[y][x] == 1:
                pygame.draw.rect(screen, GRASS, rect)
            elif world[y][x] == 2:
                pygame.draw.rect(screen, DIRT, rect)
            else:
                pygame.draw.rect(screen, SKY, rect)

def draw_player():
    rect = pygame.Rect(player_x * TILE_SIZE, player_y * TILE_SIZE, TILE_SIZE, TILE_SIZE)
    pygame.draw.rect(screen, PLAYER_COLOR, rect)

def draw_buttons():
    for name, rect in buttons.items():
        pygame.draw.rect(screen, BUTTON_COLOR, rect)
        label = font.render(name.capitalize(), True, TEXT_COLOR)
        label_rect = label.get_rect(center=rect.center)
        screen.blit(label, label_rect)

# Game loop
while True:
    screen.fill(SKY)
    draw_world()
    draw_player()
    draw_buttons()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        elif event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos
            for name, rect in buttons.items():
                if rect.collidepoint(mx, my):
                    if name == "up":
                        player_y = max(0, player_y - 1)
                    elif name == "down":
                        player_y = min(rows - 1, player_y + 1)
                    elif name == "left":
                        player_x = max(0, player_x - 1)
                    elif name == "right":
                        player_x = min(cols - 1, player_x + 1)
                    elif name == "grass":
                        world[player_y][player_x] = 1
                    elif name == "dirt":
                        world[player_y][player_x] = 2
                    elif name == "clear":
                        world[player_y][player_x] = 0

    pygame.display.flip()
    clock.tick(30)