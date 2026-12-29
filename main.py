import pygame
pygame.init()

screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("BuckshotPy")

run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    screen.fill("darkolivegreen")
    pygame.draw.rect(screen, "green", (490, 640, 300, 80))
    pygame.display.flip()

pygame.quit()