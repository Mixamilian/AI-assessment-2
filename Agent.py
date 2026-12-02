
import random


from main import *

class Agent:

    def __init__(self, x, y, colour, name):
        self.x = x
        self.y = y
        self.colour = colour
        self.name = name

    def movement(self, environment):
        move = [(0,-1),(0,1),(-1,0),(1,0),(1,1),(1,-1),(-1,1),(-1,-1)]
        valid =[]

        for i, j in move:
            mx, my = self.x + i, self.y + j
            if 0 <= mx <environment.size and  0 <= my <environment.size:
                valid.append((mx, my))

        if len(valid)>0:
            self.x, self.y =random.choice(valid)

