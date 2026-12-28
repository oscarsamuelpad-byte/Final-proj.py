from gun import gun

class person:
    def __init__(self, health=3, items=None, turn=1, usecan = 1, card = 0):
        self.health = health
        self.items = [] if items is None else items
        self.turn = turn
        self.usecan = usecan
        self.card = card

    def shoot(self, selected, gun):
        shot = gun.barrel.pop()
        if shot == "loaded":
            selected.health -= 1
            
        elif shot == "empty":
            pass

        if self.card:
            self.card = 0
        else:
            self.turn = 0

    def use(self, gun, used):
        if self.usecan == 1 and used in self.items:
            if used == "bandage":
                self.health = min(self.health + 1, 3)
            
            elif used == "card":
                self.card = 1

            elif used == "glasses":
                if gun.barrel[-1] == "loaded":
                    print("loaded")
                else:
                    print("empty")

            self.items.remove(used)  
            self.usecan = 0
                
            
    

    