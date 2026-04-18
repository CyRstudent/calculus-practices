import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-np.pi, np.pi, 100)
y = np.linspace(-np.pi, np.pi, 100)

X, Y = np.meshgrid(x, y)

Z = np.sin(X) * np.cos(Y)

fig, ax = plt.subplots(figsize=(8, 6))

contour_fill = ax.contourf(X, Y, Z, levels=20, cmap='RdBu')
cbar = fig.colorbar(contour_fill)
cbar.set_label('f(x, y) value')

ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_title(r'$f(x, y) = \sin(x)\cos(y)$')

plt.show()