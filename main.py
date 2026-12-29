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


bucky_box = pygame.Rect(515, 60, 250, 250)
me_box = pygame.Rect(540, 460, 200, 80)
inv_slots = [pygame.Rect(350 + i*150, 570, 120, 120) for i in range(4)] # basically make the boxes but 4 cus of the slots

player = person()
dealer = bucky()
state.players = [player, dealer] #Finally using the list made in gameState

msg = "It's Bucky or You... "
bucky_time = 0
hurt = False #This is for bucky status for changing when he looks hurt or not

run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    screen.fill("darkolivegreen")
    pygame.draw.rect(screen, "green", (490, 640, 300, 80))
    pygame.display.flip()

pygame.quit()