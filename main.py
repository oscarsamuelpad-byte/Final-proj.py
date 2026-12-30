import pygame

from person import person
from bucky import bucky
from gameState import state
from gun import shared_gun
from assets import load_all, load_sound


pygame.init()
screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("BuckshotPy")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 28) # Will add better fonts :]
img = load_all()
boom = load_sound("explosion")
reload = load_sound("reload")
empty = load_sound("click")
heal = load_sound("heal")
card = load_sound("card")
visible = load_sound("visible")
buckyUse = load_sound("buckyUse")

item_info = {
    "bandage": "Heals 1 HP",
    "card": "Next turn's yours!",
    "glasses": "A peek into your future!",
}

bucky_box = pygame.Rect(515, 60, 250, 250)
me_box = pygame.Rect(540, 460, 200, 80)
inv_slots = [pygame.Rect(1100, 75 + i*150, 120, 120) for i in range(4)] # basically make the boxes but 4 cus of the slots
gb_screen = pygame.Rect(125, 140, 210, 240)

player = person()
dealer = bucky()
state.players = [player, dealer] #Finally using the list made in gameState
item_done = False


def write(text, y):
    line = ""
    for word in text.split():
        test = (line + " " + word).strip()
        if font.size(test)[0] > gb_screen.width and line:
            screen.blit(font.render(line, True, (15, 56, 15)), (gb_screen.x, y))
            line = word
            y += 22
        else:
            line = test
    screen.blit(font.render(line, True, (15, 56, 15)), (gb_screen.x, y))

msg = "It's Bucky or You... "
bucky_time = 0
reset_time = 0
flash_time = 0
reload_time = 0
explode_start = None
hurt = False #This is for bucky status for changing when he looks hurt or not

run = True
while run:
    now = pygame.time.get_ticks()
    alive = not state.isOver() #Basically for checking if game is over or not 

    if alive and now >= reset_time:
        msg = "It's Bucky or You..."
        hurt = False

    for event in pygame.event.get(): # Standard procedure, if quit via X button on window then quit blablabla
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            player = person()
            dealer = bucky()
            shared_gun.barrel.clear()
            state.players = []
            state.roundCheck()
            state.players = [player, dealer]
            state.turn = 1

            msg = "It's Bucky or You..."
            bucky_time = reset_time = flash_time = reload_time = 0
            explode_start = None
            hurt = False
            item_done = False



        elif (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1
              and state.turn == 1 and alive):
            selected = None
            if bucky_box.collidepoint(event.pos):
                selected = dealer
            elif me_box.collidepoint(event.pos):
                selected = player

            if selected:
                shot = player.shoot(selected)
                if len(shared_gun.barrel) == 3 and not state.isOver():
                    reload_time = now + 2000
                    reload.play()

                if selected == dealer and shot == "loaded": # What msg to show depending on if loaded or empty shell
                    hurt = True
                    msg = "BOOM!"
                    boom.play()
                    explode_start = now
                elif selected == player and shot == "loaded":
                    msg = "Oops"
                    boom.play()
                    flash_time = now + 400
                elif selected == dealer and shot == "empty":
                    msg = "*click* empty shot..."
                    empty.play()
                elif selected == player and shot == "empty":
                    msg = "*click* empty shot! Go Again!"
                    empty.play()

                bucky_time = now + 1500 #bucky no action for 1.5 seconds so players can read text and process
                reset_time = now + 1500
            else:
                for slot, item in zip(inv_slots, player.items):
                    if slot.collidepoint(event.pos) and player.usecan == 1:
                        shell = shared_gun.barrel[-1]
                        player.use(item)
                        if item == "bandage":
                            heal.play()
                            msg = "+1 HP... Bandage Used!"
                        elif item == "card":
                            card.play()
                            msg = "Next turn's yours"
                        elif item == "glasses":
                            msg = "Your fate is: " + shell
                            visible.play()
                        reset_time = now + 3000
                        break

    if state.turn == 0 and alive and now >= bucky_time and now >= reload_time: #BUCKY TURN!
        if not item_done:
            usedItem = dealer.choose_use()
            item_done =True
            if usedItem:
                buckyUse.play()
                msg = "Bucky used " + usedItem

        else:
            selected, shot = dealer.choose_shoot(player)
            item_done = False
            if len(shared_gun.barrel) == 3 and not state.isOver:
                reload.play()
                reload_time = now + 2000
            if selected == player and shot == "loaded":
                msg = "Lucky Bucky Scores! -1 HP"
                boom.play()
                flash_time = now + 400
            elif selected == dealer and shot == "loaded":
                msg = "That oughta hurt for poor Bucky!"
                boom.play()
                hurt = True
                explode_start = now
            elif selected == dealer and shot =="empty":
                msg = "*click* Bucky shoots himself... No Bullets! He goes again!"
                empty.play()
            elif selected == player and shot =="empty":
                msg = " *click* Unlucky Bucky!"
                empty.play()
                
        bucky_time = now + 1500
        reset_time = now + 1500
            


    screen.fill("darkolivegreen")
    screen.blit(img["gameboy"], (4,14))

    if hurt:
        screen.blit(img["hurt"], bucky_box)
    else:
        screen.blit(img["bucky"], bucky_box)
    screen.blit(img["gun"], (490, 340))
    screen.blit(img["me"], me_box)
    for slot, item in zip(inv_slots, player.items):
        screen.blit(img[item], slot)



    if explode_start != None:
        number = (now - explode_start) // 80
        if number < len(img["explode"]):
            screen.blit(img["explode"][number], bucky_box)

    write(f"Bucky's HP: {dealer.health}", 150)
    write(f"Your HP: {player.health}", 175)
    write(msg, 215)

    if now < reload_time:
        write("Reloading... +2 New Items.. ENJOY!", 315)
    if player.health <= 0:
        write("Bucky wins tonight!", 315)
    elif dealer.health <= 0:
        write("R.I.P Bucky! You will NOT be missed!", 315)

    if state.isOver():
        write("Press R to restart", 370)
    else:
        hint = font.render("Press R to restart", True, "white")
        screen.blit(hint, hint.get_rect(bottomright = (1260, 700)))

    for slot, item in zip(inv_slots, player.items):
        if slot.collidepoint(pygame.mouse.get_pos()):
            tip = font.render (item_info[item], True, "white")
            box = tip.get_rect(topright = (pygame.mouse.get_pos()[0] - 10, pygame.mouse.get_pos()[1]+10))
            pygame.draw.rect(screen, (15, 56, 15), box.inflate(16, 10))
            screen.blit(tip, box)



    if now < flash_time:
        white = pygame.Surface((1280, 720))
        white.fill("white")
        white.set_alpha((flash_time - now) * 255 // 400)
        screen.blit(white, (0,0))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()