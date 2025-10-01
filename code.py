import pygame
import random

# Initialize Pygame
pygame.init()
pygame.mixer.init()

# load sounds
jump_sound = pygame.mixer.Sound("C:/Users/Divyesh/OneDrive/Documents/Desktop/game/jump.mp3")
game_over_sound = pygame.mixer.Sound("C:/Users/Divyesh/OneDrive/Documents/Desktop/game/jump.mp3")

# Screen settings
WIDTH, HEIGHT = 700, 900
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Icy Tower Clone")

#load and scale background image 
background_image = pygame.image.load("C:/Users/Divyesh/OneDrive/Documents/Desktop/game/background_image.png")
background_image = pygame.transform.scale(background_image,(WIDTH,HEIGHT))

#load and scale player image with transparency
raw_player_image = pygame.image.load("C:/Users/Divyesh/OneDrive/Documents/Desktop/game/char.png").convert_alpha()
player_width,player_height = 50,60
pygame_image = pygame.transform.scale(raw_player_image,(player_height,player_width))


#platform settings
platform_width = 100
platform_height = 15

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 100, 255)
BLACK = (0, 0, 0)

# Clock
clock = pygame.time.Clock()
FPS = 60

# Platforms
platforms = [[WIDTH // 2 - platform_width // 2, HEIGHT - 50,platform_width,platform_height]]
for i in range(7):
    x = random.randint(0, WIDTH - platform_width)
    y = HEIGHT - (i * 50)
    platforms.append([x, y,platform_width,platform_height])

score = 0
scroll_y = 0

# Player
player_width,player_height =40,50
platforms = [[WIDTH // 2 - platform_width //2, HEIGHT - 50,platform_width,10]]
player_x = WIDTH // 2 - player_width //2
player_y = HEIGHT - 150

player_vel_y =0
gravity = 0.5
jump_power = -15
move_speed = 5


def draw():
    screen.blit(background_image,(0,0))
    screen.blit(raw_player_image, (player_x, player_y))
    for plat in platforms:
        pygame.draw.rect(screen,WHITE, pygame.Rect(plat))
        pygame.draw.rect(screen,BLACK,pygame.Rect(plat),2)
    pygame.display.update()

# Game loop
running = True
while running:
    clock.tick(FPS)
    keys = pygame.key.get_pressed()

    # Handle quit
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Horizontal movement
    if keys[pygame.K_LEFT]:
        player_x -= move_speed
    if keys[pygame.K_RIGHT]:
        player_x += move_speed


    if player_x < 0:
        player_x = WIDTH
    elif player_x > WIDTH:
        player_x = 0

    # Gravity
    player_vel_y += gravity
    player_y += player_vel_y

    # Platform collision
    for plat in platforms: 
        if (
            player_x + player_width > plat[0]
            and player_x < plat[0] + plat[2]
            and player_y + player_height > plat[1]
            and player_y + player_height < plat[1] + plat[3]
            and player_vel_y > 0
        ):
            player_vel_y = jump_power
            jump_sound.play()

    # Scrolling
    if player_y < HEIGHT // 3:
        scroll_y = HEIGHT // 3 - player_y
        player_y = HEIGHT // 3
        for plat in platforms:
            plat[1] += scroll_y
        score += scroll_y

    # Game over
    if player_y > HEIGHT:
        game_over_sound.play()
        print("Game Over! Score:", score)
        running = False

    # Remove off-screen platforms and add new ones
    platforms = [plat for plat in platforms if plat[1] < HEIGHT]
    while len(platforms) < 8:
        x = random.randint(0, WIDTH - platform_width)
        y = platforms[-1][1] - random.randint(15,100)
        platforms.append([x, y, 100, 10])


    
    draw()

# --- Game Over screen starts here ---
font = pygame.font.SysFont(None, 48)
text = font.render(f"Game Over! Score: {score}", True, BLACK)
text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))

screen.fill(WHITE)
screen.blit(text, text_rect)
pygame.display.update()

# Wait for user to close window or 5 seconds timeout
wait_time = 5000  # milliseconds
start_time = pygame.time.get_ticks()
waiting = True
while waiting:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            waiting = False
    if pygame.time.get_ticks() - start_time > wait_time:
        waiting = False

pygame.quit()
