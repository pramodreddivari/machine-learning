"""NumPy is a Python library.

NumPy is used for working with arrays.

NumPy is short for "Numerical Python"."""
"""NumPy (Numerical Python) is a Python library for:

Working with arrays (similar to lists, but faster and more powerful)

Doing math operations on data quickly

Handling large datasets

It’s used in Data Science, Machine Learning, Image Processing, Statistics, etc."""


#1d array
import numpy as np
a = np.array([1, 2, 3, 4, 5])
print(a)
#2d array
a=np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(a)
#3d array
arr = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])
print(arr)

#Access Array Elements
a=np.array((1,2,3,4,5))
print(a[2])
print(a[0]+a[2])

a=np.array(((1,2,3,4,5),(6,7,8,9,10)))
print(a[0,2])


arr = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])

print(arr[0, 1, 2])

#Creating Arrays in Different Ways
a=np.zeros((2,3))
print(a)

a=np.full([2,3],1)
print(a)
import random
a=np.random.rand(2,3)
print(a)

a=np.ones([2,3])
print(a)

a=np.eye(2)
print(a)

a=np.arange(0,10,2)
print(a)

a=np.linspace(0,1,5)
print(a)


#array operations
a=np.array([1,2,3,4,5])
b=np.array([6,7,8,9,10])
print(a+b)
print(a*b)
print(np.sqrt(a))
print(np.sqrt(a))   # Square root
print(np.mean(a))   # Average
print(np.max(a))    # Maximum value
print(np.min(a))    # Minimum value

a=np.array([[1,2,3,4],[6,7,8,9]])
print(a.size)
print(a.shape)
print(a.dtype)