from person import person
from gun import gun
import random

class bucky(person):
    def __init__(self, health=3, items=None, turn=0, usecan = 1, card = 0, known = 0, chose = 0):
        super().__init__(health, items, turn)
        self.known = known
        self.select = chose



        