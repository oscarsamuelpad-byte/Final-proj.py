import pygame

from person import person
from bucky import bucky
from gameState import state
from gun import shared_gun
from assets import load_all


pygame.init()
screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("BuckshotPy")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 40) # Will add better fonts :]
img = load_all()


run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    screen.fill("darkolivegreen")
    pygame.draw.rect(screen, "green", (490, 640, 300, 80))
    pygame.display.flip()

pygame.quit()