import tkinter as tk
from Agent import *
from grid import *

class Simulation:
    def __init__(self, window):
        self.window = window
        self.window.title("Terminator Simulation")

        self.environment = grid(size = 20)
        self.cellSize = 25

        self.canvas = tk.Canvas(self.window, self.environment.size, bg = "white")
        self.canvas.pack( padx = 5, pady = 5)

        self.active = False
        self.Start_button = tk.Button(self.window, Text = "Start", command = self.Start)
        self.Start_button.pack( pady = 5)

        self.draw_grid()