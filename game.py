import pygame
import sys
import random

pygame.init()

# screen
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Shooting Game 🔫")

# colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)

# font
font = pygame.font.SysFont(None, 40)

# player
player_x = 375
player_y = 500
speed = 5

# bullets
bullets = []
bullet_speed = 7

# enemies
enemies = []
enemy_speed = 3

# score
score = 0

clock = pygame.time.Clock()

game_over = False

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if not game_over:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bullets.append([player_x + 20, player_y])

    keys = pygame.key.get_pressed()
    if not game_over:
        if keys[pygame.K_LEFT]:
            player_x -= speed
        if keys[pygame.K_RIGHT]:
            player_x += speed

    # spawn enemies
    if not game_over and random.randint(1, 30) == 1:
        enemies.append([random.randint(0, 750), 0])

    screen.fill(WHITE)

    # draw player
    pygame.draw.rect(screen, RED, (player_x, player_y, 50, 50))

    # update bullets safely
    for bullet in bullets[:]:
        bullet[1] -= bullet_speed
        if bullet[1] < 0:
            bullets.remove(bullet)
        else:
            pygame.draw.rect(screen, BLACK, (bullet[0], bullet[1], 5, 10))

    # update enemies safely
    for enemy in enemies[:]:
        enemy[1] += enemy_speed
        pygame.draw.rect(screen, GREEN, (enemy[0], enemy[1], 50, 50))

        # game over condition
        if enemy[1] > 550:
            game_over = True

    # collision
    for bullet in bullets[:]:
        for enemy in enemies[:]:
            if (bullet[0] > enemy[0] and bullet[0] < enemy[0] + 50 and
                bullet[1] > enemy[1] and bullet[1] < enemy[1] + 50):
                
                bullets.remove(bullet)
                enemies.remove(enemy)
                score += 1
                break

    # show score
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    # game over text
    if game_over:
        over_text = font.render("GAME OVER", True, RED)
        screen.blit(over_text, (300, 250))

    pygame.display.flip()
    clock.tick(60)