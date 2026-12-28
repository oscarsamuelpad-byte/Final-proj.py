from gun import shared_gun

class gameState:
    def __init__(self, turn=1):
        self.turn = turn #turn counter (1 for you, 0 for bucky)

    def roundCheck(self):
        if not shared_gun.barrel: #if the gun is empty
            shared_gun.reload() #name speaks for itself, reloads. look to gun.py for details

state= gameState() #anticrash
state.roundcheck() #reloads start of round


