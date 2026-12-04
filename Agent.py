
import random


from main import *

class Agent:

    def __init__(self, x, y, colour, name, target, vision):
        self.x = x
        self.y = y
        self.colour = colour
        self.name = name
        self.target = target
        self.state = "Wandering"
        self.vision = vision
        self.terminal = False




    def movement(self, environment, agentList, obstacleList):



        move = [(0,-1),(0,1),(-1,0),(1,0),(1,1),(1,-1),(-1,1),(-1,-1)]
        valid =[]

        for i, j in move:
            mx, my = self.x + i, self.y + j
            if 0 <= mx <environment.size and  0 <= my <environment.size and (mx,my) not in obstacleList:
                occupied = False
                if occupied == False:
                    for agent in agentList:
                        if agent.x == mx and agent.y == my:
                            if agent != self and agent != self.target:
                                occupied = True
                                break
                if occupied == False:
                    valid.append((mx, my))

        if self.name != "John Connor":
            pyth = ((self.x - self.target.x)**2 + (self.y - self.target.y)**2)**0.5
        elif self.name == "John Connor":
            pyth = ((self.x - self.target[0])**2 + (self.y - self.target[1])**2)**0.5
        else:
            pyth = 100000


        if pyth <= self.vision:
            self.state = "Active"
            if self.terminal ==False:
                print(self.name +" has found "+ self.target.name)
                self.terminal = True

        else:
            self.state = "Wandering"

        if len(valid) > 0 and self.state == "Wandering":
            self.x, self.y = random.choice(valid)
        elif self.state == "Active" or self.state == "Protect":
            best_distance = 1000000
            best_move = []
            for possible in valid:
                if self.name != "John Connor":
                    distance = (possible[0]-self.target.x)**2 + (possible[1]-self.target.y)**2
                else:
                    distance = (possible[0]-self.target[0])**2 + (possible[1]-self.target[1])**2
                if distance<best_distance:
                    best_distance = distance
                    best_move = possible

# T-800 logic
            if self.name == "T-800":
                if self.state != "Protect" and best_distance == 0:
                    self.x,self.y = self.x, self.y
                else:
                    self.x, self.y = best_move


            if self.name == "T-1000":
                self.x, self.y = best_move

            if self.name == "John Connor":
                self.x, self.y = best_move


