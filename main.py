#Important Imports of modules and classes from other files 
import pygame
from person import person
from bucky import bucky
from gameState import state
from gun import shared_gun
from assets import load_all, load_sound

#pygame Set-up
pygame.init()
screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("BuckshotPy")
clock = pygame.time.Clock() # Important, used all over the code
font = pygame.font.Font(None, 28) # Will add better fonts :]

#Loads assets
try:
    img = load_all()
    boom = load_sound("explosion")
    reload = load_sound("reload")
    empty = load_sound("click")
    heal = load_sound("heal")
    card = load_sound("card")
    visible = load_sound("visible")
    buckyUse = load_sound("buckyUse")
    restart = load_sound("restart")
    unable = load_sound("unable")
except (FileNotFoundError, pygame.error) as error:
    print(f"Assets could not load properly! {error}")
    pygame.quit()
    raise SystemExit(1)

#Used for the hover box, its a dictionary
item_info = {
    "bandage": "Heals 1 HP",
    "card": "Next turn's yours!",
    "glasses": "A peek into your future!",
}

#Hitboxes you could say
bucky_box = pygame.Rect(515, 60, 250, 250)
me_box = pygame.Rect(540, 460, 200, 80)
inv_slots = [pygame.Rect(1100, 75 + i*150, 120, 120) for i in range(4)] # basically make the boxes but 4 cus of the slots
gb_screen = pygame.Rect(125, 140, 210, 240)

#Setup for the amount of players in the game through a list made in gameState
player = person() #building the player from person class
dealer = bucky() #building the dealer from the bucky class
state.players = [player, dealer] #Finally using the list made in gameState

#Another thing for item use check for bucky
item_done = False

#Writing rules in the screen on the left
def write(text, y):
    line = ""
    for word in text.split(): #Cuts sentences to words so we can separate, for every word in sentence:
        test = (line + " " + word).strip() #Splits text, and adds them word by word
        if font.size(test)[0] > gb_screen.width and line: #Keeps checking after every word, is it wider than the screen width?
            screen.blit(font.render(line, True, (15, 56, 15)), (gb_screen.x, y)) #FYI: (15, 56, 15) is dark green, True softens word edges
            line = word # Setup for new line for when word cant be in the same line anymore
            y += 22 # So that next line is 22px under the previous line
        else:
            line = test #If no issue, just the line
    screen.blit(font.render(line, True, (15, 56, 15)), (gb_screen.x, y)) #drawing it

#Setup for fresh game
msg = "It's Bucky or You... "
bucky_time = reset_time = flash_time = reload_time = 0
explode_start = None
hurt = False #This is for bucky status for changing when he looks hurt or not

run = True
while run: #NOW RUNNING!
    now = pygame.time.get_ticks()

    if not state.isOver() and now >= reset_time: #normal state happens 1.5 second after every action
        msg = "It's Bucky or You..."
        hurt = False

    for event in pygame.event.get(): # Standard procedure, if quit via X button on window then quit blablabla
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_r: # What happens when restart is activated
            restart.play()
            player = person()
            dealer = bucky()
            shared_gun.barrel.clear()
            state.players = []
            state.roundCheck()
            state.players = [player, dealer]
            state.playerTurn = True # So its player's turn

            msg = "It's Bucky or You..."
            bucky_time = reset_time = flash_time = reload_time = 0
            explode_start = None
            hurt = False
            item_done = False

        elif (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1
              and state.playerTurn and not state.isOver() and now >= reload_time): #What happens if players turn and they click...
            selected = None
            if bucky_box.collidepoint(event.pos): #THE BUCKY BOX CLICKED
                selected = dealer
            elif me_box.collidepoint(event.pos): # THE "Me?" BOX CLICKED
                selected = player

            if selected: #Now what happens when they click such box?
                shot = player.shoot(selected)
                if len(shared_gun.barrel) == 3 and not state.isOver():
                    reload_time = now + 2000 # Sets a 2 second window after reload 
                    reload.play()

                # What msg to show depending on if loaded or empty shell
                if selected == dealer and shot == "loaded": 
                    hurt = True
                    msg = "BOOM!"
                    boom.play()
                    explode_start = now
                elif selected == player and shot == "loaded":
                    msg = "Oops... That was a bullet to yourself!"
                    boom.play()
                    flash_time = now + 400
                elif selected == dealer and shot == "empty":
                    msg = "*click* empty shot..."
                    empty.play()
                elif selected == player and shot == "empty":
                    msg = "*click* empty shot! Go Again!"
                    empty.play()

                #Time features for delay after actions
                bucky_time = now + 1500 
                reset_time = now + 1500
            else: #What happens when you dont click any of the players
                for slot, item in zip(inv_slots, player.items): # Checks the slot and item using names of slot and item
                    if slot.collidepoint(event.pos) and player.usecan: #If that slot is clicked
                        if item == "bandage" and player.health == 3:
                            unable.play()
                            msg = "Can't heal at 3HP!"
                            reset_time = now + 1000
                        else:
                            shell = shared_gun.barrel[-1] #saves the shell info for glasses
                            player.use(item) #Use item correlating to 

                            #What happens if item (...) is used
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
                        break #break the loop after
                    elif slot.collidepoint(event.pos) and not player.usecan:
                        unable.play()
                        msg = "You can't use two items!"
                        reset_time = now + 1000

    if not state.playerTurn and not state.isOver() and now >= bucky_time and now >= reload_time: #BUCKY TURN! # Wanna add: Bucky will move only when now time >= bucky_time and reload_time so not too fast
        if not item_done:
            usedItem = dealer.choose_use() # Tells bucky to use, catches return made in bucky.py
            item_done =True #Record that Bucky has used, cannot use anymore

            if usedItem: #If already Used, play sound + show msg
                buckyUse.play()
                msg = "Bucky used " + usedItem

        else:
            selected, shot = dealer.choose_shoot(player) #Catch who bucky chooses to shoot and what bullet is shot
            item_done = False #Now that bucky has shot, next turn will allow him to use again

            #What happens depending on who bucky chooses to shoot, and what is shot
            if len(shared_gun.barrel) == 3 and not state.isOver():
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
                msg = " *click* Bucky shoots you! No Bullets..."
                empty.play()
                
        bucky_time = now + 1500 #bucky_time is so that he has to wait for 1.5 seconds until he can move again
        reset_time = now + 1500 #So after 1.5 seconds if he doesnt move, it returns to normal status
            

    
    screen.fill("darkolivegreen") #Background
    screen.blit(img["gameboy"], (4,14)) #Screen on left (4 px from left edge, 14 px down from top)

    #Change bucky sprite to hurt if hurt
    if hurt:
        screen.blit(img["hurt"], bucky_box)
    else:
        screen.blit(img["bucky"], bucky_box)

    #Shows gun and me asset    
    screen.blit(img["gun"], (490, 340))
    screen.blit(img["me"], me_box) #Attaches the me to the me_box made
    for slot, item in zip(inv_slots, player.items): #names inv_slots to slot, player.items to item
        screen.blit(img[item], slot) #Attaches img corresponding to items in slot


    #Note: Game runs 60 times a second, this basically plays frame = frame+1 of exploding every 80 ms
    if explode_start != None:
        number = (now - explode_start) // 80 
        if number < len(img["explode"]):
            screen.blit(img["explode"][number], bucky_box)

    #Basically the text in the screen on the left
    write(f"Bucky's HP: {dealer.health}", 150)
    write(f"Your HP: {player.health}", 175)
    write(msg, 215) # msg that changes throughout the code, depending on what is happening

    #The bottom section of the screen
    if now < reload_time and not state.isOver(): #Shows until now > reload_time -> normal state
        write("Reloading... And items given too! ENJOY!", 315)
    if player.health <= 0:
        write("Bucky wins tonight!", 315)
    elif dealer.health <= 0:
        write("R.I.P Bucky! You will NOT be missed!", 315)

    #Under the other prompts so it doesnt cover
    if state.isOver():
        write("Press R to restart", 370)
    else:
        hint = font.render("Press R to restart", True, "white")
        screen.blit(hint, hint.get_rect(bottomright = (1260, 700)))

    #Setup for hovering over the Items
    for slot, item in zip(inv_slots, player.items):
        if slot.collidepoint(pygame.mouse.get_pos()): # Is the box able to catch the mouse on top of it (basically is something hovering over it)
            tip = font.render (item_info[item], True, "white") #loads item_info of the corresponding item
            box = tip.get_rect(topright = (pygame.mouse.get_pos()[0] - 10, pygame.mouse.get_pos()[1]+10)) #Creates the rectangle top right of mouse(mouse_x -10 , mouse_y+10)
            pygame.draw.rect(screen, (15, 56, 15), box.inflate(16, 10)) #inflate makes another box, 16px wider, 10px taller
            screen.blit(tip, box) #draw the tip ontop of the box

    #TIP BOX FOR BUCKY AND SELF
    if me_box.collidepoint(pygame.mouse.get_pos()): # Is the box able to catch the mouse on top of it (basically is something hovering over it)
        tip = font.render ("Shoot Me?", True, "white") #loads item_info of the corresponding item
        box = tip.get_rect(topleft = (pygame.mouse.get_pos()[0] + 10, pygame.mouse.get_pos()[1]+10)) #Creates the rectangle top right of mouse(mouse_x + 10 , mouse_y+10)
        pygame.draw.rect(screen, (15, 56, 15), box.inflate(16, 10)) #inflate makes another box, 16px wider, 10px taller
        screen.blit(tip, box) #draw the tip ontop of the box
    if bucky_box.collidepoint(pygame.mouse.get_pos()): # Is the box able to catch the mouse on top of it (basically is something hovering over it)
        tip = font.render ("Shoot Bucky?", True, "white") #loads item_info of the corresponding item
        box = tip.get_rect(topleft = (pygame.mouse.get_pos()[0] + 10, pygame.mouse.get_pos()[1]+10)) #Creates the rectangle top right of mouse(mouse_x + 10 , mouse_y+10)
        pygame.draw.rect(screen, (15, 56, 15), box.inflate(16, 10)) #inflate makes another box, 16px wider, 10px taller
        screen.blit(tip, box) #draw the tip ontop of the box

    if now < flash_time: #What to show until now > flash_time
        white = pygame.Surface((1280, 720)) # cover whole screen with flash
        white.fill("white") # What makes it white
        white.set_alpha((flash_time - now) * 255 // 400) #fades
        screen.blit(white, (0,0)) #Where to draw it

    pygame.display.flip() #Basically reveals everything blit, fill, draw
    clock.tick(60)

pygame.quit()