#Make a die class that generates the random side of a 6-sided die by default and can change sides too
from random import randint

class Die:
    """A dice that randomly generates number"""

    def __init__(self, no_of_sides=6):
        """Initializes the dice attributes"""
        self.no_of_sides = no_of_sides

    def roll_dice(self):
        """Roll the dice and generate output"""
        print(randint(1,self.no_of_sides))

die = Die(10)
die.roll_dice()