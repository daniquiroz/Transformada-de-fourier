import tkinter as tk
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def Am():
    t = np.linspace(0, 10 * np.pi, 300) 
    try:
        A1 = float(entryA1.get())
        A2 = float(entryA2.get())
        w1 = float(entryw1.get())
        w2 = float(entryw2.get())
    except ValueError:
        return None, None, None

    x1 = A1 * np.cos(w1 * t)
    x2 = A2 * np.sin(w2 * t)
    senial = (A1 + A2 * np.sin(w2 * t)) * np.cos(w1 * t)   
    
    return x1, x2, senial

def graficar():
    t = np.linspace(0, 10 * np.pi, 300)
    x1, x2, senial = Am()
    
    if x1 is None: return 

    grafx1.clear()
    grafx1.plot(t, x1, color="blue", linewidth=1)
    grafx1.set_title("Señal Portadora (x1)")
    grafx1.set_xlabel("Tiempo (t)")
    grafx1.set_ylabel("Amplitud")
    grafx1.grid(True, alpha=0.3)
    
    grafx2.clear()
    grafx2.plot(t, x2, color="orange", linewidth=1)
    grafx2.set_title("Señal de Información (x2)")
    grafx2.set_xlabel("Tiempo (t)")
    grafx2.set_ylabel("Amplitud")
    grafx2.grid(True, alpha=0.3)

    grafx3.clear()
    grafx3.plot(t, senial, color="#111111", linewidth=1)
    grafx3.set_title("Señal AM Resultante (x1 + x2)")
    grafx3.set_xlabel("Tiempo (t)")
    grafx3.set_ylabel("Amplitud")
    grafx3.grid(True, alpha=0.3)

    canvas1.draw()
    canvas2.draw()
    canvas3.draw()

ventana = tk.Tk()
ventana.geometry("1200x700") 
ventana.resizable(False, False)
ventana.config(bg="#E3DEDE")
ventana.title("Amplitud Modulada")

labelTitulo = tk.Label(ventana, text="Amplitud Modulada", relief="flat", font=("Consolas", 30), bg="#F3EFEF")
labelTitulo.pack(padx=20, pady=10, fill="both")

frame = tk.Frame(ventana, bg="#CBC7C7", relief="groove", borderwidth=10)
frame.place(x=20, y=60, width=400, height=600)

texto = ( "AM (modulación de amplitud) es un método clásico de modulación analógica "
    "en el que la amplitud de la onda portadora se varía en función del valor "
    "instantáneo de la señal de información.\n\n"
    "Matemáticamente se expresa como:\n\n"
    "f(t) = [A1 + x2(t)] · cos(w1 · t)\n\n"
    "Donde la portadora es:\n"
    "x1(t) = A1 · cos(w1 · t)\n\n"
    "Y la información actúa sobre la amplitud total."
)
labelInfo = tk.Label(frame, text=texto, font=("Consolas", 12), bg="#CBC7C7", wraplength=340, justify="center")
labelInfo.pack(pady=(30, 20), padx=20)

frameinputs = tk.Frame(frame, bg="#CBC7C7")
frameinputs.pack(pady=10)
fuente_lab = ("Consolas", 12)

tk.Label(frameinputs, text="A1: ", font=fuente_lab, bg="#CBC7C7").grid(row=0, column=0, padx=5, pady=10)
entryA1 = tk.Entry(frameinputs, width=8, font=fuente_lab)
entryA1.grid(row=0, column=1, padx=5, pady=10)

tk.Label(frameinputs, text="w1: ", font=fuente_lab, bg="#CBC7C7").grid(row=0, column=2, padx=5, pady=10)
entryw1 = tk.Entry(frameinputs, width=8, font=fuente_lab)
entryw1.grid(row=0, column=3, padx=5, pady=10)

tk.Label(frameinputs, text="A2: ", font=fuente_lab, bg="#CBC7C7").grid(row=1, column=0, padx=5, pady=10)
entryA2 = tk.Entry(frameinputs, width=8, font=fuente_lab)
entryA2.grid(row=1, column=1, padx=5, pady=10)

tk.Label(frameinputs, text="w2: ", font=fuente_lab, bg="#CBC7C7").grid(row=1, column=2, padx=5, pady=10)
entryw2 = tk.Entry(frameinputs, width=8, font=fuente_lab)
entryw2.grid(row=1, column=3, padx=5, pady=10)

botonGraficar = tk.Button(frame, text="Graficar", command=graficar, font=("Consolas", 14, "bold"), bg="#D9D9D9", width=15)
botonGraficar.pack(side="bottom", pady=30)


frame_graficas = tk.Frame(ventana, bg="#E3DEDE")
frame_graficas.place(x=440, y=60, width=740, height=600)
plt.rcParams.update({'font.size': 8})


fig1, grafx1 = plt.subplots(figsize=(2.5, 2.5))
fig1.patch.set_facecolor('#F3EFEF')
grafx1.set_title("Señal Portadora (x1)")
grafx1.set_xlabel("Tiempo (t)")
grafx1.set_ylabel("Amplitud")
canvas1 = FigureCanvasTkAgg(fig1, master=frame_graficas)
canvas1.get_tk_widget().place(x=20, y=20, width=280, height=250)

tk.Label(frame_graficas, text="+", font=("Consolas", 30), bg="#E3DEDE").place(x=315, y=120)

fig2, grafx2 = plt.subplots(figsize=(2.5, 2.5))
fig2.patch.set_facecolor('#F3EFEF')
grafx2.set_title("Señal de Información (x2)")
grafx2.set_xlabel("Tiempo (t)")
grafx2.set_ylabel("Amplitud")
canvas2 = FigureCanvasTkAgg(fig2, master=frame_graficas)
canvas2.get_tk_widget().place(x=360, y=20, width=280, height=250)

tk.Label(frame_graficas, text="=", font=("Consolas", 30), bg="#E3DEDE").place(x=315, y=270)

fig3, grafx3 = plt.subplots(figsize=(5, 2))
fig3.patch.set_facecolor('#F3EFEF')
grafx3.set_title("Señal AM Resultante")
grafx3.set_xlabel("Tiempo (t)")
grafx3.set_ylabel("Amplitud")
canvas3 = FigureCanvasTkAgg(fig3, master=frame_graficas)
canvas3.get_tk_widget().place(x=20, y=330, width=620, height=230)

fig1.tight_layout()
fig2.tight_layout()
fig3.tight_layout()

ventana.mainloop()