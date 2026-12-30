from gun import shared_gun
from items import give_items

class gameState:
    def __init__(self, player_turn = True):
        self.playerTurn = player_turn #turn counter (1 for you, 0 for bucky)
        self.players = [] #Implemented same lesson from person.py, way shorter to do this instead

    def roundCheck(self):
        if not shared_gun.barrel: #if the gun is empty
            for p in self.players: #for every player, give items
                give_items(p)
            shared_gun.reload() #name speaks for itself, reloads. look to gun.py for details

    def isOver(self):
        for p in self.players:
            if p.health <=0: #checks the list of players
                return True #returns True and signify game is over
        return False #passed if return true is YA

state= gameState() #builds usable state from gameState class
state.roundCheck() #reloads (and gives item after first round) at the start of the round


