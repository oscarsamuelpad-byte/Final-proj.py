import random

class gun:
    def __init__(self, barrel = None):
        self.barrel = [] if barrel is None else barrel

    def reload(self):
        for i in range(3): # reloads till full
            self.barrel.append(random.choice(["loaded", "empty"])) # randomly chooses whether loaded or empty bullets are added

shared_gun = gun() #Building gun from gun class
