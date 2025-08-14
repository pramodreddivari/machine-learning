"""What is Matplotlib?

Matplotlib is a popular data visualization library in Python.

It lets you create 2D and 3D plots such as:

Line charts

Bar charts

Histograms

Scatter plots

Pie charts

etc.

Works well with NumPy and Pandas.

Matplotlib is a low level graph plotting library in python that serves as a visualization utility.

Matplotlib was created by John D. Hunter.

Matplotlib is open source and we can use it freely.

Matplotlib is mostly written in python, a few segments are written in C, Objective-C and Javascript for Platform compatibility."""

import matplotlib.pyplot as plt
import numpy as np
x=np.array([0,6])
y=np.array([0,250])
plt.plot(x,y)
plt.show()
print("*******************")
x=[0,1,2,3,4,5]
y=[0,10,20,30,40,50]
plt.plot(x,y)
plt.show()
print("*******************")

xpoints = np.array([1,2,6,8])
ypoints = np.array([3,8,1, 10])

plt.plot(xpoints, ypoints, 'o')
plt.show()

