import pygame
import sys
import random

# Initialize Pygame
pygame.init()
WIDTH, HEIGHT = 560, 620
TILE = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pac-Man Clone")
clock = pygame.time.Clock()

# Colors
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GHOST_COLORS = [(255, 0, 0), (255, 184, 255), (0, 255, 255), (255, 184, 82)]

# Levels
level1 = [
    "############################",
    "#............##............#",
    "#.####.#####.##.#####.####.#",
    "#o####.#####.##.#####.####o#",
    "#.####.#####.##.#####.####.#",
    "#...........GGGG...........#",
    "############################"
]

level2 = [
    "############################",
    "#............##............#",
    "#.####.##.##.##.##.####.###",
    "#o####.##....##....##.####o#",
    "#.####.#####.##.#####.####.#",
    "#....G...GGGGGGG...G.......#",
    "############################"
]

levels = [level1, level2]
level2_fruits = [(2,1), (23,1), (2,4), (23,4), (12,3), (15,3)]
start_x, start_y = 1 * TILE, 1 * TILE
player_speed = 2

# --- Helper Functions ---
def is_wall(x, y, maze):
    col, row = x // TILE, y // TILE
    if 0 <= row < len(maze) and 0 <= col < len(maze[0]):
        return maze[row][col] == "#"
    return True

def draw_maze(maze):
    for r, row in enumerate(maze):
        for c, cell in enumerate(row):
            if cell == "#":
                pygame.draw.rect(screen, BLUE, (c*TILE, r*TILE, TILE, TILE))

def draw_pacman(x, y, frame, direction):
    center = (x + TILE//2, y + TILE//2)
    radius = TILE // 2
    pygame.draw.circle(screen, YELLOW, center, radius)
    pygame.draw.circle(screen, BLACK, center, radius, 2)
    eye_offset = {
        (player_speed, 0): (-5, -7),
        (-player_speed, 0): (5, -7),
        (0, -player_speed): (-5, -7),
        (0, player_speed): (-5, 7)
    }
    offset = eye_offset.get(tuple(direction), (-5, -7))
    pygame.draw.circle(screen, BLACK, (center[0] + offset[0], center[1] + offset[1]), 3)

def show_message(message, color):
    font = pygame.font.SysFont(None, 60)
    text = font.render(message, True, color)
    screen.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2 - text.get_height()//2))
    pygame.display.flip()
    pygame.time.wait(3000)

# --- Start Screen with Design ---
def start_screen():
    font = pygame.font.SysFont(None, 70, bold=True)
    button_font = pygame.font.SysFont(None, 50, bold=True)
    start_text = font.render("PAC-MAN CLONE", True, YELLOW)
    button_text = button_font.render("START GAME", True, BLACK)
    button_rect = pygame.Rect(WIDTH//2 - 130, HEIGHT//2 + 50, 260, 70)
    waiting = True

    while waiting:
        screen.fill((0, 0, 30))  # Dark blue background

        # Draw title with shadow
        shadow = font.render("PAC-MAN CLONE", True, (0, 0, 0))
        screen.blit(shadow, (WIDTH//2 - shadow.get_width()//2 + 3, 100 + 3))
        screen.blit(start_text, (WIDTH//2 - start_text.get_width()//2, 100))

        # Draw start button
        pygame.draw.rect(screen, YELLOW, button_rect, border_radius=15)
        screen.blit(button_text, (button_rect.x + 30, button_rect.y + 15))

        # Decorative Pac-Man
        pygame.draw.circle(screen, YELLOW, (WIDTH//4, HEIGHT//2 - 50), 30)
        pygame.draw.polygon(screen, (0,0,30), [(WIDTH//4, HEIGHT//2 - 50),
                                              (WIDTH//4 + 30, HEIGHT//2 - 50 - 15),
                                              (WIDTH//4 + 30, HEIGHT//2 - 50 + 15)])

        # Decorative ghosts
        ghost_colors = [(255,0,0), (255,184,255), (0,255,255), (255,184,82)]
        for i, color in enumerate(ghost_colors):
            x = WIDTH//2 + i*60 - 90
            y = HEIGHT//2 - 100
            pygame.draw.circle(screen, color, (x, y), 20)
            pygame.draw.rect(screen, color, (x-20, y, 40, 20))
            pygame.draw.circle(screen, WHITE, (x-7, y-5), 5)
            pygame.draw.circle(screen, WHITE, (x+7, y-5), 5)
            pygame.draw.circle(screen, BLACK, (x-7, y-5), 2)
            pygame.draw.circle(screen, BLACK, (x+7, y-5), 2)

        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_rect.collidepoint(event.pos):
                    waiting = False

# --- Level 2 Confirmation Screen ---
def level2_confirm_screen():
    font = pygame.font.SysFont(None, 50)
    button_font = pygame.font.SysFont(None, 40)
    text = font.render("Level 2 is ready!", True, YELLOW)
    yes_text = button_font.render("Yes", True, BLACK)
    no_text = button_font.render("No", True, BLACK)
    yes_button = pygame.Rect(WIDTH//2 - 150, HEIGHT//2, 100, 50)
    no_button = pygame.Rect(WIDTH//2 + 50, HEIGHT//2, 100, 50)
    waiting = True
    while waiting:
        screen.fill(BLACK)
        screen.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2 - 100))
        pygame.draw.rect(screen, YELLOW, yes_button)
        pygame.draw.rect(screen, YELLOW, no_button)
        screen.blit(yes_text, (yes_button.x + 20, yes_button.y + 10))
        screen.blit(no_text, (no_button.x + 20, no_button.y + 10))
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if yes_button.collidepoint(event.pos):
                    return True
                elif no_button.collidepoint(event.pos):
                    return False

def get_valid_directions(x, y, maze):
    directions = []
    for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
        if not is_wall(x + dx*TILE, y + dy*TILE, maze):
            directions.append((dx, dy))
    return directions

# --- Main Game Loop ---
def game_loop():
    current_level = 0
    score = 0
    health = 3
    hits = 0

    while current_level < len(levels):
        maze = levels[current_level]
        ROWS, COLS = len(maze), len(maze[0])
        player_x, player_y = start_x, start_y
        direction = [0,0]
        frame = 0

        foods = []
        ghosts = []
        fruits = []

        for r, row in enumerate(maze):
            for c, cell in enumerate(row):
                if cell == ".":
                    foods.append(pygame.Rect(c*TILE+TILE//3, r*TILE+TILE//3, 6, 6))
                elif cell == "o":
                    foods.append(pygame.Rect(c*TILE+TILE//3, r*TILE+TILE//3, 10, 10))
                elif cell == "G":
                    ghosts.append([c*TILE, r*TILE, random.choice([(1,0),(-1,0),(0,1),(0,-1)])])

        # Fruits and extra ghosts for level 2
        if current_level == 0:
            fruit_positions = [(5,1), (20,1), (5,4), (20,4)]
        else:
            fruit_positions = level2_fruits
            ghosts = [
                [5*TILE, 5*TILE, (1,0)],
                [10*TILE, 5*TILE, (0,1)],
                [15*TILE, 5*TILE, (-1,0)],
                [20*TILE, 5*TILE, (0,-1)],
                [8*TILE, 3*TILE, (1,0)],
                [17*TILE, 3*TILE, (-1,0)]
            ]
        for col, row in fruit_positions:
            if maze[row][col] != "#":
                fruits.append(pygame.Rect(col*TILE+TILE//4, row*TILE+TILE//4, TILE//2, TILE//2))

        running = True
        while running:
            clock.tick(60)
            frame += 1
            screen.fill(BLACK)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()

            # Input
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]: direction = [-player_speed,0]
            if keys[pygame.K_RIGHT]: direction = [player_speed,0]
            if keys[pygame.K_UP]: direction = [0,-player_speed]
            if keys[pygame.K_DOWN]: direction = [0,player_speed]

            # Player movement
            new_x, new_y = player_x + direction[0], player_y + direction[1]
            if not is_wall(new_x,new_y, maze):
                player_x, player_y = new_x, new_y
            player_rect = pygame.Rect(player_x, player_y, TILE-4, TILE-4)

            # Eat food
            for food in foods[:]:
                if player_rect.colliderect(food):
                    foods.remove(food)
                    score += 10

            # Collect fruits
            for fruit in fruits[:]:
                if player_rect.colliderect(fruit):
                    fruits.remove(fruit)
                    score += 50

            # Level complete
            if not foods and not fruits:
                if current_level == 0:
                    continue_level2 = level2_confirm_screen()
                    if not continue_level2:
                        start_screen()
                        current_level = 0
                        score = 0
                        hits = 0
                        health = 3
                        break
                current_level += 1
                running = False
                break

            # Ghost movement
            ghost_speed = player_speed + (1 if current_level==1 else 0)
            for i, ghost in enumerate(ghosts):
                gx, gy, gdir = ghost
                new_gx = gx + gdir[0]*ghost_speed
                new_gy = gy + gdir[1]*ghost_speed
                if is_wall(new_gx,new_gy, maze):
                    valid_dirs = get_valid_directions(gx, gy, maze)
                    if valid_dirs:
                        ghost[2] = random.choice(valid_dirs)
                else:
                    ghost[0], ghost[1] = new_gx, new_gy
                ghost_rect = pygame.Rect(ghost[0], ghost[1], TILE-4, TILE-4)

                if player_rect.colliderect(ghost_rect):
                    hits += 1
                    if hits > health:
                        show_message("GAME OVER!", (255,0,0))
                        pygame.quit()
                        sys.exit()
                    else:
                        player_x, player_y = start_x, start_y
                        direction = [0,0]

            # Draw everything
            draw_maze(maze)
            for food in foods:
                pygame.draw.rect(screen, WHITE, food)
            for fruit in fruits:
                pygame.draw.circle(screen, RED, (fruit.x+fruit.width//2, fruit.y+fruit.height//2), fruit.width//2)
            for i, ghost in enumerate(ghosts):
                color = GHOST_COLORS[i % len(GHOST_COLORS)]
                pygame.draw.circle(screen, color, (ghost[0]+TILE//2, ghost[1]+TILE//2), TILE//2-2)
            draw_pacman(player_x, player_y, frame, direction)

            # HUD
            font = pygame.font.SysFont(None,30)
            score_text = font.render(f"Score: {score}", True, WHITE)
            health_text = font.render(f"Lives: {health-hits}", True, WHITE)
            screen.blit(score_text, (10, HEIGHT-30))
            screen.blit(health_text, (WIDTH-100, HEIGHT-30))

            pygame.display.flip()

    show_message("YOU WON ALL LEVELS!", YELLOW)
    pygame.quit()
    sys.exit()

# --- Main ---
start_screen()
game_loop()