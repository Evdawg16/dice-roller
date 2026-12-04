import random

class Dice:
    def __init__(self, sides=6):
        self.sides = sides

    def roll(self):
        return random.randint(1, self.sides)

while True:
    choice = input("Roll a dice?? (y/n): ")
    
    if choice == 'y':
        dice = Dice()
        result = dice.roll()
        print(f"You rolled a: {result}!!")

    elif choice == 'n':
        print("Thanks for playing!!")
        break

    else:
        print("Invalid input. Please enter 'y' or 'n'.")