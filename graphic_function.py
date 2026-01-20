import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import numpy as np

# Intervalos de la gráfica
a = 20
b = 22

def f(x):
    return x * np.cos(7*x) + np.sin(3*x)

# Generar gráfica
x = np.linspace(a, b, 200)
y = f(x)

plt.figure(figsize=(10, 6))
plt.plot(x, y, label=r'$f(x) = x \cos(7x) + \sin(3x)$')
plt.title(r'Gráfica de $f(x) = x \cos(7x) + \sin(3x)$ en el intervalo')
plt.xlabel('$x$')
plt.ylabel('$y$')
plt.grid(True)
plt.legend()
plt.show()