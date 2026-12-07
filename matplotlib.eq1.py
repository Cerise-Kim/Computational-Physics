import numpy as np
import matplotlib.pyplot as plt

x=np.linspace(0, 5)
f = lambda x: np.cos(x)*np.cosh(x)-1
plt.plot(x, f(x))
plt.show()