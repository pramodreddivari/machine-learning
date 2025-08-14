import numpy as np
"""The Difference Between Copy and View
The main difference between a copy and a view of an array is that the copy is a new array, and the view is just a view of the original array.

The copy owns the data and any changes made to the copy will not affect original array, and any changes made to the original array will not affect the copy.

The view does not own the data and any changes made to the view will affect the original array, and any changes made to the original array will affect the view.
"""

#copy
#copy does not change or effect original data
arr = np.array([1, 2, 3, 4, 5])
x=arr.copy()
arr[0]=10
print(arr)
print(x)
#view
#view changes or effect original data
arr = np.array([1, 2, 3, 4, 5])
x = arr.view()
arr[0] = 42

print(arr)
print(x)

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

newarr = arr.reshape(4, 3)
print(newarr)

newarr = arr.reshape(2, 3, 2)

print(newarr)



arr = np.array([1, 2, 3])

for x in arr:
  print(x)


arr = np.array([[1, 2, 3], [4, 5, 6]])

for x in arr:
  print(x)



arr = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])

for x in arr:
  print(x)  

arr = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

for x in np.nditer(arr):
  print(x)

arr = np.array([1, 2, 3])

for idx, x in np.ndenumerate(arr):
  print(idx, x)

arr1 = np.array([1, 2, 3])

arr2 = np.array([4, 5, 6])

arr = np.concatenate((arr1, arr2))

print(arr)


a=np.array([1,2,3,4,5])
b=np.array([6,7,8,9,10])
print(np.append(a,b))
