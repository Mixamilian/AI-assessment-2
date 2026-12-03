
import random


from main import *

class Agent:

    def __init__(self, x, y, colour, name, target):
        self.x = x
        self.y = y
        self.colour = colour
        self.name = name
        self.target = target
        self.state = "Wandering"



    def movement(self, environment):



        move = [(0,-1),(0,1),(-1,0),(1,0),(1,1),(1,-1),(-1,1),(-1,-1)]
        valid =[]

        for i, j in move:
            mx, my = self.x + i, self.y + j
            if 0 <= mx <environment.size and  0 <= my <environment.size:
                valid.append((mx, my))

        if self.name != "John Connor":
            pyth = ((self.x - self.target.x)**2 + (self.y - self.target.y)**2)**0.5
        else:
            pyth = 5

        if pyth <= 3:
            self.state = "Active"
        else:
            self.state = "Wandering"

        if len(valid) > 0 and self.state == "Wandering":
            self.x, self.y = random.choice(valid)
        elif self.state == "Active":
            best_distance = 1000000
            best_move = []
            for possible in valid:
                distance = (possible[0]-self.target.x)**2 + (possible[1]-self.target.y)**2
                if distance<best_distance:
                    best_distance = distance
                    best_move = possible
            self.x, self.y = best_move

