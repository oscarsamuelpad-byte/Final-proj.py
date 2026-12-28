from gun import shared_gun

class gameState:
    def __init__(self, turn=1):
        self.turn = turn

    def roundCheck(self):
        if not shared_gun.barrel: #if the gun is empty
            shared_gun.reload()

state= gameState() #anticrash


