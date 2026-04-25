import tkinter as tk
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

t = np.linspace(0, 10 * np.pi, 300)

canvas = None

def limpiar_grafica():
    global canvas
    if canvas:
        canvas.get_tk_widget().destroy()

def graficar_resultado(y_values, titulo):
    global canvas
    limpiar_grafica()
    
    fig, ax = plt.subplots(figsize=(5, 4), dpi=100)
    ax.plot(t, y_values, color="#2C3E50", linewidth=1.5)
    ax.set_title(titulo, fontname="Consolas")
    ax.grid(True, linestyle='--')
    
    canvas = FigureCanvasTkAgg(fig, master=ventana)
    canvas.draw()
    canvas.get_tk_widget().place(x=450, y=300, width=700, height=380)

def funcionCuadrada():
    try:
        n_max = int(entryN.get())
        y = np.zeros_like(t)
        for n in range(1, n_max + 1, 2):
            armonico = (4 / (np.pi * n)) * np.sin(n * t)
            y += armonico
        graficar_resultado(y, f"Onda Cuadrada (n={n_max})")
    except ValueError:
        pass
    
def funcionTriangular():
    try:
        n_max = int(entryN.get())
        y = np.zeros_like(t)
        for n in range(1, n_max + 1, 2):
            signo = (-1)**((n-1)//2)
            armonico = signo * (8 / (np.pi**2 * n**2)) * np.sin(n * t)
            y += armonico
        graficar_resultado(y, f"Onda Triangular (n={n_max})")
    except ValueError:
        pass

def funcionSierra():
    try:
        n_max = int(entryN.get())
        y = np.zeros_like(t)
        for n in range(1, n_max + 1):
            armonico = (2 / (np.pi * n)) * ((-1)**(n+1)) * np.sin(n * t)
            y += armonico
        graficar_resultado(y, f"Onda Diente de Sierra (n={n_max})")
    except ValueError:
        pass


ventana = tk.Tk()
ventana.geometry("1200x700") 
ventana.resizable(False, False)
ventana.config(bg="#E3DEDE")
ventana.title("Transformada de fourier")

labelTitulo = tk.Label(ventana, text="Transformada de fourier", relief="flat", font=("Consolas", 30), bg="#F3EFEF")
labelTitulo.pack(padx=20, pady=10, fill="both")

frame = tk.Frame(ventana, bg="#CBC7C7", relief="groove", borderwidth=10)
frame.place(x=20, y=80, width=400, height=600)

texto = (
    "Cualquier función periódica, por compleja o 'discontinua' que parezca, "
    "puede reconstruirse mediante la suma de funciones sinusoidales simples (senos y cosenos).\n\n"
    
    "• Función Triangular: Presenta una forma de picos de montaña. Se construye sumando "
    "únicamente armónicos impares cuyas amplitudes decaen rápidamente (1/n²). Debido a esto, "
    "converge pronto y muestra transiciones suaves.\n\n"
    
    "• Función Cuadrada: Alterna entre valores constantes (+A y -A). Se genera sumando "
    "armónicos impares con amplitudes de decaimiento lento (1/n). Los saltos instantáneos "
    "producen el fenómeno de Gibbs (pequeños picos) en las esquinas.\n\n"
    
    "• Función Diente de Sierra: Sube linealmente y cae abruptamente. A diferencia de las "
    "anteriores, esta requiere de TODOS los armónicos (pares e impares) para romper la "
    "simetría y lograr su forma de rampa característica.\n\n"
    
    "Matemáticamente, la serie de Fourier se expresa como:\n\n"
    "f(t) = a0/2 + Σ [ an * cos(nωt) + bn * sin(nωt) ]\n\n"
    "Donde:\n"
    "  - a0: Valor promedio (componente de CD).\n"
    "  - an, bn: Coeficientes que determinan la amplitud de cada armónico.\n"
    "  - n: Número del armónico (1, 2, 3...).\n"
    "  - ω: Frecuencia angular fundamental."
)
labelInfo = tk.Label(frame, text=texto, font=("Consolas", 10), bg="#CBC7C7", wraplength=350, justify="center")
labelInfo.pack(pady=(30, 20), padx=20)


frameinput = tk.Frame(ventana, bg="#CBC7C7", relief="groove", borderwidth=10)
frameinput.place(x=450, y=80, width=700, height=220) # Aumenté un poco el alto por los botones

labeintruccion = tk.Label(frameinput, text="Generador de ondas\nIngrese el número de armónicos a sumar:",  font=("Consolas", 13), bg="#CBC7C7", justify="center")
labeintruccion.pack(pady=(15, 10))

frame_n = tk.Frame(frameinput, bg="#CBC7C7")
frame_n.pack(pady=5)

labelInput = tk.Label(frame_n, text="n: ", font=("Consolas", 12), bg="#CBC7C7")
labelInput.pack(side="left")

entryN = tk.Entry(frame_n, font=("Consolas", 12), width=10)
entryN.pack(side="left") 

frame_botones = tk.Frame(frameinput, bg="#CBC7C7")
frame_botones.pack(pady=20)

botonCuadrada = tk.Button(frame_botones, text="Cuadrada", font=("Consolas", 11),  command=funcionCuadrada, width=15)
botonCuadrada.pack(side="left", padx=5)

botonTriangular = tk.Button(frame_botones, text="Triangular", font=("Consolas", 11), command=funcionTriangular, width=15)
botonTriangular.pack(side="left", padx=5)

botonSierra = tk.Button(frame_botones, text="Sierra", font=("Consolas", 11), command=funcionSierra, width=15)
botonSierra.pack(side="left", padx=5)

ventana.mainloop()
