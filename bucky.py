from person import person
from gun import shared_gun
from gameState import state
import random

class bucky(person):
    def __init__(self, health=3, items=None, usecan = 1, extra = 0, known = 0):
        super().__init__(health, items, usecan, extra)# inherits health, items, usecan, extra
        self.known = known # special variable for bucky to know bullet status later on


    def use(self, used):
        if self.usecan == 1 and used in self.items: #if havent use item and whatever is used is in the self item
            if used == "bandage":
                self.health = min(self.health + 1, 3)#heal up to 3 only 
            
            elif used == "card":
                self.extra = 1

            elif used == "glasses": # special to bucky
                if shared_gun.barrel[-1] == "loaded": 
                    self.known = 1 # bucky now knows

            self.items.remove(used)  #removes whatever was used by bucky
            self.usecan = 0 # can no longer use
    
    def action(self, player): #automation of bucky's actions (non-player)
        usable = [item for item in self.items if item != "bandage" or self.health < 3] # bucky's usables are anything except bandage if his health is 3

        if usable:
            if self.health == 1 and "bandage" in usable: # critical case where bucky is 1 hp, will prioritise healing immediately before anything 
                self.use("bandage")
            else:
                self.use(random.choice(usable))#else just randomise pick whatever is usable

        if self.known:
            selected = player # bucky will select player as target if he knows the bullet is loadded
        else:
            selected = random.choice([self, player]) # randomly decides whether to shoot himself or player

        self.shoot(selected) # automated action of bucky that shoots after using items
        self.known = 0 # removes his bias to shoot you

    def commit(self):
        if state.turn == 0:
            self.action()



        



