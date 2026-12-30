import os 
import pygame

assets = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")

def load_img(name, size):
    path = os.path.join(assets, name + ".png")
    img = pygame.image.load(path).convert_alpha()
    return pygame.transform.scale(img, size)

def load_sound(name):
    return pygame.mixer.Sound(os.path.join(assets, name + ".wav"))

def load_all():
    return {
        "bucky": load_img("bucky_Default", (250, 250)),
        "hurt": load_img("bucky_Inflicted", (250, 250)),
        "gun": load_img("game_Gun", (300, 100)),
        "me": load_img("game_Me", (200, 80)),
        "glasses": load_img("item_Glasses", (120, 120)),
        "card": load_img("item_Card", (120, 120)),
        "bandage": load_img("item_Bandage", (120, 120)),
        "explode": [load_img(f"{i}_exp", (250, 250)) for i in range(17)],
        "gameboy": load_img("screen", (435, 705)),
    }