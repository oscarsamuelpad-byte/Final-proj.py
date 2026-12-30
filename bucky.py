from person import person
from gun import shared_gun
from gameState import state
import random

class bucky(person):
    def __init__(self):
        super().__init__()# inherits __init__ of person
        self.seen = None # Special trait to bucky since he's automated


    def use(self, used):
        if self.usecan and used in self.items: #if havent use item and whatever is used is in the self item
            if used == "bandage":
                self.health = min(self.health + 1, 3)#heal up to 3 only 
            
            elif used == "card":
                self.extra = True

            elif used == "glasses": # special to bucky
                self.seen = shared_gun.barrel[-1]

            self.items.remove(used)  #removes whatever was used by bucky
            self.usecan = False # can no longer use


    def choose_use(self):
        usable = []
        for item in self.items:
            if item != "bandage" or self.health < 3:
                usable.append(item) # bucky's usables are anything except bandage if his health is 3
        used = None

        if usable:
            if self.health == 1 and "bandage" in usable: # Prioritise healing immediately before anything, when HP is 1 
                used = "bandage"
            else:
                used = random.choice(usable)#else just randomise pick whatever is usable
            self.use(used)
            return used

    def choose_shoot(self, player): #automation of bucky's actions (non-player)
        if self.seen == "loaded":
            selected = player # bucky will select player as target if he knows the bullet is loadded
        elif self.seen == "empty":
            selected = self
        else:
            selected = random.choice([self, player]) # randomly decides whether to shoot himself or player

        shot = self.shoot(selected) # automated action of bucky that shoots after using items
        self.seen = None # removes his bias to shoot you
        return selected, shot





        



