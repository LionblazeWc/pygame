import pygame
import random
import math

# Initialize
pygame.init()
WIDTH, HEIGHT = 800, 480
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Slither Arena")

# Colors
BG = (30, 30, 30)
FRUIT_COLOR = (255, 100, 0)
FONT = pygame.font.SysFont(None, 36)

# Player name (no input in Pydroid, so default)
player_name = "Micah"

# Snake class
class Snake:
    def __init__(self, name, color, start_pos):
        self.name = name
        self.color = color
        self.body = [pygame.Vector2(start_pos)]
        self.radius = 10
        self.speed = 3
        self.direction = pygame.Vector2(1, 0)
        self.alive = True
        self.target_timer = 0
        self.exploded = False

    def move(self, target=None, others=[]):
        if target:
            screen_center = pygame.Vector2(WIDTH // 2, HEIGHT // 2)
            move_dir = (target - screen_center).normalize()
            self.direction = move_dir
        elif self.name != player_name:
            self.target_timer -= 1
            if self.target_timer <= 0:
                angle = random.uniform(0, 2 * math.pi)
                self.direction = pygame.Vector2(math.cos(angle), math.sin(angle))
                self.target_timer = random.randint(60, 180)

            # Avoid other snakes
            for other in others:
                if other != self and other.alive:
                    dist = self.body[-1].distance_to(other.body[-1])
                    if dist < 100:
                        away = self.body[-1] - other.body[-1]
                        if away.length() > 0:
                            self.direction = away.normalize()

        new_head = self.body[-1] + self.direction * self.speed
        self.body.append(new_head)
        while len(self.body) > 150:
            self.body.pop(0)

    def draw(self, camera_offset):
        for pos in self.body:
            screen_pos = pos - camera_offset
            pygame.draw.circle(screen, self.color, (int(screen_pos.x), int(screen_pos.y)), int(self.radius))
        name_pos = self.body[-1] - camera_offset
        name_text = FONT.render(self.name, True, (255, 255, 255))
        screen.blit(name_text, (int(name_pos.x) - 20, int(name_pos.y) - 25))

    def check_self_collision(self):
        head = self.body[-1]
        for segment in self.body[:-20]:
            if head.distance_to(segment) < self.radius:
                self.alive = False

    def check_collision_with(self, other):
        head = self.body[-1]
        for segment in other.body:
            if head.distance_to(segment) < self.radius + other.radius:
                self.alive = False

# Fruit burst on death
def spawn_fruit_burst(position, count=12):
    for _ in range(count):
        angle = random.uniform(0, 2 * math.pi)
        dist = random.randint(10, 50)
        offset = pygame.Vector2(math.cos(angle), math.sin(angle)) * dist
        fruits.append(position + offset)

# Setup
player = Snake(player_name, (0, 200, 0), (0, 0))
bots = []
bot_names = ["Zig", "Byte", "Noodle", "Dash", "Loop", "Hex", "Slime"]
for i in range(5):
    name = random.choice(bot_names)
    color = (random.randint(100, 255), 0, 0)
    pos = (random.randint(-400, 400), random.randint(-240, 240))
    bots.append(Snake(name, color, pos))

camera_offset = pygame.Vector2(0, 0)
fruits = [pygame.Vector2(random.randint(-800, 800), random.randint(-480, 480)) for _ in range(10)]
fruit_radius = 8
target_pos = None

# Touch control
def get_touch():
    global target_pos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return "QUIT"
        elif event.type == pygame.MOUSEBUTTONDOWN:
            target_pos = pygame.Vector2(event.pos)
        elif event.type == pygame.MOUSEMOTION:
            if pygame.mouse.get_pressed()[0]:
                target_pos = pygame.Vector2(event.pos)
        elif event.type == pygame.MOUSEBUTTONUP:
            target_pos = None
    return None

# Game loop
clock = pygame.time.Clock()
running = True
while running:
    screen.fill(BG)
    result = get_touch()
    if result == "QUIT":
        break

    if not player.alive:
        screen.fill((255, 255, 255))
        game_over = FONT.render("Game Over", True, (200, 0, 0))
        name_text = FONT.render(f"{player.name} has perished!", True, (0, 0, 0))
        screen.blit(game_over, (WIDTH // 2 - 80, HEIGHT // 2 - 40))
        screen.blit(name_text, (WIDTH // 2 - 120, HEIGHT // 2 + 10))
        pygame.display.flip()
        continue

    # Move snakes
    player.move(target_pos, bots)
    for bot in bots:
        if bot.alive:
            bot.move(None, [player] + bots)

    camera_offset = player.body[-1] - pygame.Vector2(WIDTH // 2, HEIGHT // 2)

    # Fruit logic
    for i, fruit in enumerate(fruits):
        screen_pos = fruit - camera_offset
        pygame.draw.circle(screen, FRUIT_COLOR, (int(screen_pos.x), int(screen_pos.y)), fruit_radius)

        if player.body[-1].distance_to(fruit) < player.radius + fruit_radius:
            fruits[i] = pygame.Vector2(random.randint(-800, 800), random.randint(-480, 480))
            player.speed += 0.2
            player.radius += 0.2

        for bot in bots:
            if bot.alive and bot.body[-1].distance_to(fruit) < bot.radius + fruit_radius:
                fruits[i] = pygame.Vector2(random.randint(-800, 800), random.randint(-480, 480))
                bot.speed += 0.1
                bot.radius += 0.1

    # Collision checks
    player.check_self_collision()
    for bot in bots:
        if bot.alive:
            bot.check_self_collision()
            bot.check_collision_with(player)
            player.check_collision_with(bot)
            for other in bots:
                if other != bot and other.alive:
                    bot.check_collision_with(other)

    # Fruit burst on death
    for snake in [player] + bots:
        if not snake.alive and not snake.exploded:
            spawn_fruit_burst(snake.body[-1])
            snake.exploded = True

    # Draw snakes
    player.draw(camera_offset)
    for bot in bots:
        if bot.alive:
            bot.draw(camera_offset)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()