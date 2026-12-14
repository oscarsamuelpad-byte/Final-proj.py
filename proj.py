import pygame
pygame.init()

screen = pygame.display.set_mode((1280, 1080))
pygame.display.set_caption("Hello to the pygame world")

run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

pygame.quit()