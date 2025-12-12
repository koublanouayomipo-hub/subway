import pygame
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Subway Surfers Simple Clone")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GROUND_HEIGHT = HEIGHT - 70

# Game variables
clock = pygame.time.Clock()
FPS = 60

# Player settings
player_width, player_height = 50, 70
player_x = 100
player_y = GROUND_HEIGHT - player_height
player_vel_y = 0
gravity = 0.8
jump_power = -15
is_jumping = False

# Obstacle settings
obstacle_width, obstacle_height = 50, 50
obstacle_speed = 7
obstacle_list = []

# Score
score = 0
font = pygame.font.SysFont(None, 36)

# Function to draw player
def draw_player(x, y):
    pygame.draw.rect(screen, (0, 128, 255), (x, y, player_width, player_height))

# Function to draw obstacles
def draw_obstacle(obstacle):
    pygame.draw.rect(screen, (255, 0, 0), obstacle)

# Function to display score
def draw_score(score):
    text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(text, (10, 10))

# Function to check collision
def check_collision(player_rect, obstacles):
    for obstacle in obstacles:
        if player_rect.colliderect(obstacle):
            return True
    return False

# Game loop
running = True
spawn_timer = 0

while running:
    clock.tick(FPS)
    screen.fill(WHITE)

    # Draw ground
    pygame.draw.rect(screen, (50, 205, 50), (0, GROUND_HEIGHT, WIDTH, 70))

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Player jumping
    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE] and not is_jumping:
        player_vel_y = jump_power
        is_jumping = True

    # Update player position
    player_vel_y += gravity
    player_y += player_vel_y

    if player_y >= GROUND_HEIGHT - player_height:
        player_y = GROUND_HEIGHT - player_height
        player_vel_y = 0
        is_jumping = False

    player_rect = pygame.Rect(player_x, player_y, player_width, player_height)
    draw_player(player_x, player_y)

    # Spawn obstacles every 90 frames (~1.5 seconds)
    spawn_timer += 1
    if spawn_timer > 90:
        spawn_timer = 0
        obstacle_x = WIDTH
        obstacle_y = GROUND_HEIGHT - obstacle_height
        obstacle = pygame.Rect(obstacle_x, obstacle_y, obstacle_width, obstacle_height)
        obstacle_list.append(obstacle)

    # Move obstacles
    for obstacle in obstacle_list[:]:
        obstacle.x -= obstacle_speed
        draw_obstacle(obstacle)

        if obstacle.x + obstacle_width < 0:
            obstacle_list.remove(obstacle)
            score += 1  # Increase score when player successfully avoids obstacle

    # Check collisions
    if check_collision(player_rect, obstacle_list):
        # Game over
        print("Game Over! Your score:", score)
        running = False

    draw_score(score)
    pygame.display.update()

pygame.quit()