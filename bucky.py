from person import person

class bucky(person):
    def __init__(self, health=3, items=None, turn=0, usecan = 1, card = 0, known = 0):
        super().__init__(health, items, turn)
        self.known = known

    def shoot(self, selected, gun):
        if gun == "loaded":
            if self.known:
                selected = "you"
 
            selected.health -= 1
            
        elif gun == "empty":
            pass

        if self.card:
            self.card = 0
        else:
            self.turn = 0



        