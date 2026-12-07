import tkinter as tk
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# X = 13 (Bogdan Gabriel), Y = 7 (Zaharia)
X = 13
Y = 7

df = pd.read_csv("data.csv")

fereastra = tk.Tk()
fereastra.title("Grafice data.csv - Zaharia Bogdan Gabriel")
fereastra.geometry("850x550")

cadru_butoane = tk.Frame(fereastra)
cadru_butoane.pack(pady=10)

cadru_grafic = tk.Frame(fereastra)
cadru_grafic.pack(fill=tk.BOTH, expand=True)


def curata_grafic():
    for widget in cadru_grafic.winfo_children():
        widget.destroy()
    plt.close("all")


def afiseaza_toate():
    curata_grafic()
    fig, ax = plt.subplots(figsize=(8, 4.5))
    df[["Durata", "Puls", "MaxPuls", "Calorii"]].plot(ax=ax)
    ax.set_title("Toate valorile (Durata, Puls, MaxPuls, Calorii)")
    canvas = FigureCanvasTkAgg(fig, master=cadru_grafic)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


def afiseaza_primele_x():
    curata_grafic()
    fig, ax = plt.subplots(figsize=(8, 4.5))
    df[["Durata", "Puls", "Calorii"]].head(X).plot(ax=ax)
    ax.set_title(f"Primele {X} valori (Durata, Puls, Calorii)")
    canvas = FigureCanvasTkAgg(fig, master=cadru_grafic)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


def afiseaza_ultimele_y():
    curata_grafic()
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ultimele = df[["Durata", "Puls"]].tail(Y)
    # X % 6 == 1 -> albastru, galben si marker triunghi in sus ('^')
    ax.plot(ultimele.index, ultimele["Durata"], color="blue", marker="^", label="Durata")
    ax.plot(ultimele.index, ultimele["Puls"], color="yellow", marker="^", label="Puls")
    ax.set_title(f"Ultimele {Y} valori (Durata si Puls)")
    ax.legend()
    canvas = FigureCanvasTkAgg(fig, master=cadru_grafic)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


btn1 = tk.Button(cadru_butoane, text="Toate valorile", command=afiseaza_toate)
btn1.pack(side=tk.LEFT, padx=8)

btn2 = tk.Button(cadru_butoane, text=f"Primele {X} valori", command=afiseaza_primele_x)
btn2.pack(side=tk.LEFT, padx=8)

btn3 = tk.Button(cadru_butoane, text=f"Ultimele {Y} valori", command=afiseaza_ultimele_y)
btn3.pack(side=tk.LEFT, padx=8)

afiseaza_toate()
fereastra.mainloop()
