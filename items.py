import random

AvailableItems = ["bandage", "card", "glasses"]
MaxItems = 4

def give_items(person, amount=2):
    for i in range(amount):
        if len(person.items) < MaxItems:
            person.items.append(random.choice(AvailableItems))