import random
import time

class Dice:
    def __init__(self, sides=6):
        self.sides = sides

    def roll(self):
        return random.randint(1, self.sides)

while True:
    choice = input("Roll a dice?? (y/n): ")
    
    if choice == 'y':
        print("How many sides do you want for your dice?? (enter for defualt option of 6): ")
        sides_input = input()
        if sides_input.isdigit():
            sides = int(sides_input)
        else:
            sides = 6

        dice = Dice(sides)
        result = dice.roll()
        print("Rolling the dice...")
        time.sleep(1)
        print(f"You rolled a: {result}!!")

    elif choice == 'n':
        print("Thanks for playing!!")
        break

    else:
        print("Invalid input. Please enter 'y' or 'n'.")