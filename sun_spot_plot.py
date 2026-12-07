import numpy as np
import matplotlib.pyplot as plt
year, nspots, sd, n1, n2 = np.loadtxt('C:/Users/lsmco/OneDrive - 홍천여자고등학교/문서/Python/SN_d_tot_V2.0.csv', \
                                     delimiter=';', unpack=True)

plt.plot(year, nspots)
plt.show()