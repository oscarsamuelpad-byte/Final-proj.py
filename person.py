from gun import shared_gun
from gameState import state
from items import AvailableItems, MaxItems

class person:
    def __init__(self, health=3, items=None, usecan = 1, extra = 0): #Every entity (you included) presets
        self.health = health # by default 3 to start the game
        self.items = [] if items is None else items # so that you and bucky can have different items
        self.usecan = usecan # usecan, persons ability to use is 1 by default
        self.extra = extra #for the card things

    def shoot(self, selected): #The ability to shoot
        shot = shared_gun.barrel.pop() #Record the bullet shot for identification
        if shot == "loaded": #this is where identification is used
            selected.health -= 1
            
        elif shot == "empty": # not really needed but for simplicitys sake
            if selected == self: # cool but important feature, shoot self and empty will reward with extra turn
                self.extra = 1

        if self.extra: #checks if the card to have another turn is owned
            self.extra = 0
        else:
            state.turn = 1 - state.turn #NEXT TURN! (also dont confuse, it basically goes 0101010)

        self.usecan = 1 #gives you the ability to use again
        state.roundCheck()

    def use(self, used):#The ability to use (giving life to items)
        if self.usecan == 1 and used in self.items:
            if used == "bandage":
                self.health = min(self.health + 1, 3) #can heal, but if you have 3 -> your loss
            
            elif used == "card": #gives you epic card status (basically you have another turn, look up for details)
                self.extra = 1

            elif used == "glasses": #Basically just for users specifically (might move this to players only actually)
                if shared_gun.barrel[-1] == "loaded":
                    print("loaded")
                else:
                    print("empty")

            self.items.remove(used)  #removes the iten used from your item list 
            self.usecan = 0 #removes your rights to use, you can only shoot now
                
            
    

    