import pygame
import random
import pyttsx3

pygame.init()

# Window configuration
width = 600
height = 400
game_window = pygame.display.set_mode((width, height))
pygame.display.set_caption("Snake - RNVSJ")

# Colors
white = (255, 255, 255)
black = (0, 0, 0)
red = (255, 0, 0)

font = pygame.font.SysFont(None, 50)
small_font = pygame.font.SysFont(None, 30)

clock = pygame.time.Clock()

# -----------------------------
# MULTILINE TEXT HELPER
# -----------------------------
def draw_multiline(text, font, color, surface, x, y, spacing=5):
    lines = text.split("\n")
    for line in lines:
        img = font.render(line, True, color)
        surface.blit(img, (x, y))
        y += img.get_height() + spacing

# -----------------------------
# MENU SCREEN
# -----------------------------
def menu_screen():
    waiting = True
    while waiting:
        game_window.fill(black)

        title = font.render("feed wade the snake :D", True, white)
        start_msg = small_font.render("Press SPACE to Start", True, white)

        game_window.blit(title, (width//2 - title.get_width()//2, 120))
        game_window.blit(start_msg, (width//2 - start_msg.get_width()//2, 200))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    waiting = False

# -----------------------------
# GAME OVER SCREEN
# -----------------------------
def game_over_screen():
    engine = pyttsx3.init()
    engine.say("Wade is disappointed in you.") 
    engine.runAndWait()
    waiting = True
    while waiting:
        game_window.fill(black)

        over = font.render("oh no, wade died D:", True, red)

        text = (
            "Press SPACE for Menu\n"
            "Tip: Next time please be careful with wade,\n"
            "he doesn't like being eliminated."
        )

        game_window.blit(over, (width//2 - over.get_width()//2, 120))

        draw_multiline(
            text,
            small_font,
            white,
            game_window,
            width//2 - 200,
            200
        )

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    menu_screen()
                    game_loop()

# -----------------------------
# MAIN GAME LOOP
# -----------------------------
def game_loop():
    x = 300
    y = 200
    velocity = 10
    x_change = 0
    y_change = 0

    snake_list = []
    snake_length = 1

    apple_x = random.randrange(0, width, 10)
    apple_y = random.randrange(0, height, 10)

    score = 0
    speed = 8

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x_change = -velocity
                    y_change = 0
                elif event.key == pygame.K_RIGHT:
                    x_change = velocity
                    y_change = 0
                elif event.key == pygame.K_UP:
                    y_change = -velocity
                    x_change = 0
                elif event.key == pygame.K_DOWN:
                    y_change = velocity
                    x_change = 0

        x += x_change
        y += y_change

        game_window.fill(black)

        # Draw score
        score_text = small_font.render(f"Score: {score}", True, white)
        game_window.blit(score_text, (10, 10))

        # Draw apple
        pygame.draw.rect(game_window, red, [apple_x, apple_y, 10, 10])

        # Update snake body
        snake_list.append([x, y])
        if len(snake_list) > snake_length:
            del snake_list[0]

        # Draw snake
        for segment in snake_list:
            pygame.draw.rect(game_window, white, [segment[0], segment[1], 10, 10])

        # Apple collision
        if x == apple_x and y == apple_y:
            apple_x = random.randrange(0, width, 10)
            apple_y = random.randrange(0, height, 10)
            snake_length += 1
            score += 1
            speed += 0.5

        # Self collision
        head = [x, y]
        if head in snake_list[:-1]:
            game_over_screen()

        # Border collision
        if x < 0 or x >= width or y < 0 or y >= height:
            game_over_screen()

        pygame.display.update()
        clock.tick(speed)

    pygame.quit()
    quit()

# -----------------------------
# RUN GAME
# -----------------------------
menu_screen()
game_loop()
