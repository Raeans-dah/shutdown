import pygame
import random

pygame.init()

# screen
width = 400
height = 600
screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("Flappy Bird")

# colors
white = (255,255,255)
green = (0,200,0)
blue = (135,206,250)

# bird
bird_x = 50
bird_y = 300
bird_velocity = 0
gravity = 0.5

# pipe
pipe_width = 60
pipe_gap = 150
pipe_x = width
pipe_height = random.randint(100,400)

clock = pygame.time.Clock()
score = 0

running = True

while running:

    clock.tick(60)
    screen.fill(blue)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird_velocity = -8

    # bird physics
    bird_velocity += gravity
    bird_y += bird_velocity

    # move pipe
    pipe_x -= 3

    if pipe_x < -pipe_width:
        pipe_x = width
        pipe_height = random.randint(100,400)
        score += 1

    # draw bird
    pygame.draw.circle(screen, (255,255,0), (bird_x,bird_y), 15)

    # draw pipes
    pygame.draw.rect(screen, green, (pipe_x,0,pipe_width,pipe_height))
    pygame.draw.rect(screen, green, (pipe_x,pipe_height+pipe_gap,pipe_width,height))

    # collision
    if bird_y < 0 or bird_y > height:
        running = False

    if bird_x + 15 > pipe_x and bird_x - 15 < pipe_x + pipe_width:
        if bird_y - 15 < pipe_height or bird_y + 15 > pipe_height + pipe_gap:
            running = False

    pygame.display.update()

print("Game Over! Score:",score)

pygame.quit()