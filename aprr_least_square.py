# Este script crea una función aproximada a partir de los puntos x e y 
# Particularmente quería una función que tomara ciertos valores aproximados
# para dibujar un gráfico para la sección de ecuaciones no lineales.
# Como el documento en el cual me basé no especificaba nada de la función,
# era solo un gráfico, no podría haberlo imitado con precisión en latex. Entonces
# opté por realizar este script con ayuda de IA para lograrlo.

# Para buscar la función aproximada se usó mínimos cuadrados y una familia
# de funciones racionales.
import numpy as np
# import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# Tus puntos de prueba
x = np.array([0.87, 1.79, 2.63, 3.17, 4, 5.01, 6, 8, 10])
y = np.array([11.66, 3.78, 0.0, -1.36, -2.0, -1.56, -1.0, -0.45, -0.1])

# Definición del modelo racional
def model(x, a, b, c, d, e, f):
    return (a*(x**2) + b*x + c) / (d*(x**2) + e*x + f)

# Ajuste por curva
popt, _ = curve_fit(model, x, y, p0=[1, 1, 1, 1, 1, 1])
a, b, c, d, e, f = popt
print(f"Parámetros óptimos:\na = {a:.4f}\nb = {b:.4f}\nc = {c:.4f}\nd = {d:.4f}\ne = {e:.4f}\nf = {f:.4f}")

# Gráfica comparativa
# plt.figure()
# plt.scatter(x, y, marker='o', label='Datos originales')
# x_fit = np.linspace(min(x), max(x), 300)
# plt.plot(x_fit, model(x_fit, a, b, c, d), label='Ajuste racional')
# plt.axhline(0, linewidth=0.5)
# plt.xlabel('x')
# plt.ylabel('y')
# plt.title('Ajuste de función racional a los datos dados')
# plt.legend()
# plt.show()
