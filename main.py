import tkinter as tk
from Agent import *
from grid import *

class Simulation:
    def __init__(self, window):
        self.window = window
        self.window.title("Terminator Simulation")

        self.environment = grid(size = 20)
        self.cellSize = 25

        dimentions = self.environment.size *self.cellSize
        self.canvas = tk.Canvas(self.window, width = dimentions, height = dimentions, bg = "white")
        self.canvas.pack( padx = 5, pady = 5)


        self.john = Agent(1,1,"blue","John Connor", self.environment.safeZone,2)
        self.t1000 = Agent(18,1,"red","T-1000",self.john,3)
        self.t800 = Agent(1, 18, "green", "T-800", self.john,3)


        self.active = False
        self.Start_button = tk.Button(self.window, text = "Start", command = self.startSimulation)
        self.Start_button.pack( pady = 5)

        self.draw_grid()

    def draw_grid(self):

        self.canvas.delete("all")
        for x in range(self.environment.size):
            for y in range(self.environment.size):
                gap = 5
                x1 = (x * self.cellSize) + gap
                y1 = (y * self.cellSize) + gap
                x2 = (x1 + self.cellSize) -gap
                y2 = (y1 + self.cellSize) - gap

                if ((x,y) in self.environment.obstacles):
                    self.canvas.create_rectangle(x1,y1,x2,y2,fill = "black")
                elif ((x,y) == self.environment.safeZone):
                    self.canvas.create_rectangle(x1,y1,x2,y2,fill = "yellow")
                else:
                    self.canvas.create_rectangle(x1, y1, x2, y2, fill = "grey")

        for agent in [self.john, self.t800, self.t1000]:
            gap = 5
            x1 = (agent.x * self.cellSize) + gap
            y1 = (agent.y * self.cellSize) + gap
            x2 = (x1 + self.cellSize) -gap
            y2 = (y1 + self.cellSize) - gap

            self.canvas.create_rectangle(x1, y1, x2, y2, fill = agent.colour)

    def updateSimulation(self):
        if self.active == True:

            agentList = [self.john, self.t800, self.t1000]
            obstacleList = self.environment.obstacles


            self.john.movement(self.environment,agentList,obstacleList)
            self.t800.movement(self.environment,agentList,obstacleList)
            self.t1000.movement(self.environment,agentList,obstacleList)

            if (self.t1000.state == "Active" and self.t800.state == "Active"):
                self.t800.target = self.t1000
                print("T-800 is now in pursuit of T-1000")
                self.t800.state = "Protect"
                self.t800.vision = 20
            else:
                self.t800.target = self.john
                self.t800.vision = 10


            if (self.t1000.x == self.john.x and self.t1000.y == self.john.y):
                print("T-1000 has killed john")
                self.startSimulation()
                return
            elif(self.t800.x == self.t1000.x and self.t800.y == self.t1000.y):
                print("T-800 has killed t1000")
                self.startSimulation()
                return
            elif(self.john.x == self.environment.safeZone[0] and self.john.y == self.environment.safeZone[1]):
                print("John has Reached the SafeZone")
                self.startSimulation()
                return

            self.draw_grid()
            self.window.after(100,self.updateSimulation)




    def startSimulation(self):
        if self.active == False:
            self.active = True
            self.Start_button.config(text = "Stop")
            self.updateSimulation()
        else:
             self.active = False
             self.Start_button.config(text="Start")





if __name__ == "__main__":
    window = tk.Tk()
    sim = Simulation(window)
    window.mainloop()