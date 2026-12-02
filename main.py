import tkinter as tk
from math import *
from plot import plotter
from tkinter import ttk, messagebox
def half_div_method(func, a, b, e):
    left = func(a)
    right = func(b)
    if (left>0 and right<0) or (left<0 and right>0):
        while True:
            C = (a+b)/2
            if (func(C)>0 and func(a)>0) or (func(C)<0 and func(a)<0):
                a = C
            else:
                b = C
            if abs(a-b)<e:
                return C
    else:
        return False


def string_to_lambda(string):
    return eval(f"lambda x:{string}")

class HalvDivision(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Решение половинным делением")
        self.geometry("800x600")
        self.function = tk.StringVar(value="sin(x)")
        self.x_min = tk.StringVar(value = "-10")
        self.x_max = tk.StringVar(value = "10")
        self.a = tk.StringVar()
        self.b = tk.StringVar()
        self.e = tk.StringVar(value = "0.0001")

        controls = ttk.Frame(self, padding=12)
        controls.pack()
        ttk.Label(controls, text="f(x)=").pack(side="left")
        entry = ttk.Entry(controls, textvariable = self.function, width=35)
        entry.pack(side="left", padx = 6)
        ttk.Label(controls, text = "от").pack(side="left")
        Entryplotmin=ttk.Entry(controls, textvariable=self.x_min, width=7)
        Entryplotmin.pack(side="left", padx=4)
        ttk.Label(controls, text="до").pack(side="left")
        Entryplotmax = ttk.Entry(controls, textvariable=self.x_max, width=7)
        Entryplotmax.pack(side="left", padx=4)
        Btn1 = ttk.Button(controls, text="Построить", command=self.plot)
        Btn1.pack(side="left", padx=6)

        halvdiv = ttk.Frame(self, padding = 12)
        halvdiv.pack()
        ttk.Label(halvdiv, text="a=").pack(side="left")
        entrya = ttk.Entry(halvdiv,textvariable = self.a, width=7)
        entrya.pack(side="left", padx=6)
        ttk.Label(halvdiv, text="b=").pack(side="left")
        entryb = ttk.Entry(halvdiv,textvariable = self.b, width=7)
        entryb.pack(side="left", padx=4)
        entrye = ttk.Entry(halvdiv,textvariable = self.e, width=7)
        entrye.pack(side="left", padx=4)
        Btn2 = ttk.Button(halvdiv, text="Посчитать", command=self.half_div_method)
        Btn2.pack(side="left", padx=6)
    def plot(self):
        print(self.function.get())
        var = string_to_lambda(self.function.get())
        print(var(5))
        plotter(var,float(self.x_min.get()),float(self.x_max.get()),500)

    def half_div_method(self):
        func = string_to_lambda(self.function.get())
        left = func(float(self.a.get()))
        right = func(float(self.b.get()))
        print(left, right)
        a = float(self.a.get())
        b = float(self.b.get())
        e = float(self.e.get())
        if (left > 0 and right < 0) or (left < 0 and right > 0):
            while True:
                C = (a + b) / 2
                if (func(C) > 0 and func(a) > 0) or (func(C) < 0 and func(a) < 0):
                    a = C
                else:
                    b = C
                if abs(a - b) < e:
                    messagebox.showinfo("Ответ", str(C))
                    return
        else:
            return



if __name__ == "__main__":
    HalvDivision().mainloop()