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


        self.john = Agent(18,1,"blue","John Connor", None)
        self.t1000 = Agent(1,18,"red","T-1000",self.john)
        self.t800 = Agent(1, 1, "green", "T-800", self.t1000)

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
            self.john.movement(self.environment)
            self.t800.movement(self.environment)
            self.t1000.movement(self.environment)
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