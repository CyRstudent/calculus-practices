import numpy as np
import matplotlib.pyplot as plt

a = np.array([[2, 1, -1], [-3, -1, 2], [1, 4, 1]])
b = np.array([3, -5, 6])

x = np.linalg.solve(a, b)

pmat = np.dot(a, x)
ver = np.allclose(pmat, b)
print(ver)