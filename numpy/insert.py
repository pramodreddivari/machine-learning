#insert() – Insert elements
import numpy as np
arr = np.array([1, 2, 3, 4])
new_arr = np.insert(arr, 2, 99)   # Insert 99 at index 2
print(new_arr)  # [ 1  2 99  3  4]
#2️⃣ delete() – Remove elements
arr = np.array([10, 20, 30, 40])
new_arr = np.delete(arr, 1)  # Delete index 1
print(new_arr)  # [10 30 40]
#3️⃣ sort() – Sort elements
arr = np.array([5, 1, 4, 2])
sorted_arr = np.sort(arr)
print(sorted_arr)  # [1 2 4 5]

#4️⃣ append() – Add elements
arr = np.array([1, 2, 3])
new_arr = np.append(arr, [4, 5])
print(new_arr)  # [1 2 3 4 5]

#5️⃣ split() – Split into multiple arrays
arr = np.array([10, 20, 30, 40, 50, 60])
split_arr = np.split(arr, 3)  # Split into 3 parts
print(split_arr)  # [array([10, 20]), array([30, 40]), array([50, 60])]

#6️⃣ where() – Find indices with a condition
arr = np.array([5, 10, 15, 20])
indices = np.where(arr > 10)
print(indices)      # (array([2, 3]),) → indexes where condition is true
print(arr[indices]) # [15 20] → actual values

#7️⃣ searchsorted() – Find insertion index in sorted array
arr = np.array([10, 20, 30, 40])
index = np.searchsorted(arr, 25)
print(index)  # 2 → position where 25 should be inserted to keep order

