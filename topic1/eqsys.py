import numpy as np
import matplotlib.pyplot as plt

#To solve a system of equations AX = B

a = np.array([[8, 3, -2], [-4, 7, 5], [3, 4, -12]])
b = np.array([9, 15, 35])

x = np.linalg.solve(a, b)
print(f'Solution: {x}')