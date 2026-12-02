from math import *
import matplotlib.pyplot as plt

def plotter(function, x_min=-10, x_max=10, points=500):
    x_values = [x_min + (x_max - x_min)*index/(points - 1) for index in range(points)]
    y_values = [function(x) for x in x_values]

    plt.plot(x_values, y_values, label = "f(x)")
    plt.axhline(0, color="gray")
    plt.axvline(0, color="gray")
    plt.grid()
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.show()
