import numpy as np
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
x = np.linspace(0, 5, 100)
ax.plot(x, np.sin(x))

ax.set_xlabel('x')
ax.set_ylabel('y')
ax.grid(True)

plt.show()