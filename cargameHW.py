import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Window
WIDTH, HEIGHT = 500, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Car Game")
clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
RED = (200, 0, 0)
BLUE = (50, 150, 255)
BLACK = (0, 0, 0)

# Car settings
car_width, car_height = 50, 90
car_x = WIDTH // 2 - car_width // 2
car_y = HEIGHT - 120
car_speed = 6

# Obstacles
obstacles = []
obstacle_speed = 5
spawn_timer = 0

# Score
score = 0
font = pygame.font.Font(None, 36)

def draw_text(text, x, y):
    img = font.render(text, True, BLACK)
    screen.blit(img, (x, y))

# Create triangle obstacle
def create_obstacle():
    x = random.randint(50, WIDTH - 50)
    y = -60
    size = random.randint(30, 60)

    points = [
        (x, y),
        (x - size // 2, y + size),
        (x + size // 2, y + size)
    ]
    return points

# Collision detection
def check_collision(car_rect, poly):
    for point in poly:
        if car_rect.collidepoint(point):
            return True
    return False

# Game loop
running = True

while running:

    screen.fill(WHITE)
    clock.tick(60)

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Keyboard input
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        car_x -= car_speed
    if keys[pygame.K_RIGHT]:
        car_x += car_speed

    # Keep car inside screen
    car_x = max(0, min(WIDTH - car_width, car_x))

    # Car rectangle
    car_rect = pygame.Rect(car_x, car_y, car_width, car_height)

    # Spawn obstacles
    spawn_timer += 1
    if spawn_timer > 40:
        obstacles.append(create_obstacle())
        spawn_timer = 0

    # Draw & move obstacles
    for poly in obstacles[:]:

        pygame.draw.polygon(screen, RED, poly)

        for i in range(len(poly)):
            x, y = poly[i]
            poly[i] = (x, y + obstacle_speed)

        # Remove off-screen obstacle
        if poly[0][1] > HEIGHT:
            obstacles.remove(poly)
            score += 1

        # Collision
        if check_collision(car_rect, poly):
            running = False

    # Draw car
    pygame.draw.rect(screen, BLUE, car_rect)

    # Draw score
    draw_text(f"Score: {score}", 20, 20)

    pygame.display.update()

# Game Over screen
while True:

    screen.fill(WHITE)

    draw_text("GAME OVER", WIDTH//2 - 80, HEIGHT//2 - 40)
    draw_text(f"Final Score: {score}", WIDTH//2 - 90, HEIGHT//2)
    draw_text("Close window to exit", WIDTH//2 - 120, HEIGHT//2 + 40)

    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
