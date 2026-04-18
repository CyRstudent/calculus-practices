import numpy as np
import matplotlib.pyplot as plt

ls = np.linspace(0, 2*np.pi, 50)

sinx = np.sin(ls)
cosx = np.cos(ls)

fig, ax = plt.subplots()
ax.plot(ls, sinx, label='$\sin (x)$')
ax.plot(ls, cosx, label='$\cos (x)$')

ax.set_xlabel('x')
ax.set_ylabel('y')
ax.legend()
ax.grid(True)

plt.show()