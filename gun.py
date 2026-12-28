import random

class gun:
    def __init__(self, barrel = None):
        self.barrel = [] if barrel is None else barrel

    def reload(self):
        for i in range(3):
            self.barrel.append(random.choice(["loaded", "empty"]))

shared_gun = gun() #anticrash
