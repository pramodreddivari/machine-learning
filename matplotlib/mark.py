import matplotlib.pyplot as plt
import numpy as np


x=np.array([1,2,3,4])
ypoints = np.array([3, 8, 1, 10])

#plt.plot(x,ypoints, marker = '*')
plt.plot(x,ypoints, 'o:r')
plt.plot(x,ypoints, marker = 'o', ms = 20)
plt.plot(ypoints, marker = 'o', ms = 20, mec = 'r',linestyle = 'dotted')
plt.show()