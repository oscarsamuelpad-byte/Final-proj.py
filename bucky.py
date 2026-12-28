from person import person
from gun import shared_gun
from gameState import state
import random

class bucky(person):
    def __init__(self, health=3, items=None, usecan = 1, extra = 0, known = 0):
        super().__init__(health, items, usecan, extra)
        self.known = known


    def use(self, used):
        if self.usecan == 1 and used in self.items:
            if used == "bandage":
                self.health = min(self.health + 1, 3)
            
            elif used == "card":
                self.extra = 1

            elif used == "glasses":
                if shared_gun.barrel[-1] == "loaded":
                    self.known = 1
                else:
                    print("empty")

            self.items.remove(used)  
            self.usecan = 0
    
    def action(self, player): #automation of bucky's actions (non-player)
        usable = [item for item in self.items if item != "bandage" or self.health < 3]

        if usable:
            if self.health == 1 and "bandage" in usable:
                self.use("bandage")
            else:
                self.use(random.choice(usable))

        if self.known:
            selected = player
        else:
            selected = random.choice([self, player])

        self.shoot(selected)
        self.known = 0

    def commit(self):
        if state.turn == 0:
            self.action()



        



