import numpy as np
import matplotlib.pyplot as plt

fig, ax = plt.subplots()

theta = np.linspace(0, 2*np.pi, 1000)
ax.plot(np.cos(theta), np.sin(theta), 'k--', alpha=0.3)

n = 7
k = np.arange(n)
roots = np.exp(2j*np.pi*k/n)
ax.scatter(roots.real, roots.imag, s = 100, c='red')
ax.set_aspect('equal')
ax.grid(True)
ax.set_xlabel('$Re(z) \in \mathbb{R}$')
ax.set_ylabel('$Im(z) \in \mathbb{C}$')

sum = 0
for i in roots:
	sum += i

print(np.isclose(sum, 0))

plt.show()