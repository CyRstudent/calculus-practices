import numpy as np

n = 4
k = np.arange(n)

theta = 2 * np.pi * k / n
roots = np.exp(1j * theta)

for i, z in enumerate(roots):
	print(f'z_{i} = {z:.4f}')