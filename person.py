from gun import shared_gun
from gameState import state

class person:
    def __init__(self, health=3, usecan = True, extra = False): #Every entity (you included) presets
        self.health = health # by default 3 to start the game
        self.items = [] # just made it list, because its shorter when compared to older if else stuff
        self.usecan = usecan # usecan, persons ability to use is True by default
        self.extra = extra #for the card things

    def shoot(self, selected): #The ability to shoot
        shot = shared_gun.barrel.pop() #Record the bullet shot for identification
        if shot == "loaded": #this is where identification is used
            selected.health -= 1
        elif shot == "empty":
            if selected == self: # cool but important feature, shoot self and empty will reward with extra turn
                self.extra = True

        if self.extra: #checks if the card to have another turn is owned
            self.extra = False
        else:
            state.playerTurn = not state.playerTurn #NEXT TURN! (also dont confuse, it basically goes 0101010)

        self.usecan = True #gives you the ability to use again
        state.roundCheck()
        return shot

    def use(self, used):#The ability to use (giving life to items)
        if self.usecan and used in self.items:
            if used == "bandage":
                self.health = min(self.health + 1, 3) #can heal, but if you have 3 -> your loss
            
            elif used == "card": #gives you epic card status (basically you have another turn, look up for details)
                self.extra = True

            self.items.remove(used)  #removes the iten used from your item list 
            self.usecan = False #removes your rights to use, you can only shoot now
                
            
    

    