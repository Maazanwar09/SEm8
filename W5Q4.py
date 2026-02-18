import numpy as np

arr2 = np.array([10, 20, 30, 40, 50, 60])

print("First element:", arr2[0])
print("Last element:", arr2[-1])

print("Elements from index 1 to 4:", arr2[1:5])
print("Every second element:", arr2[::2])

arr3 = np.array([[1, 2, 3],
                 [4, 5, 6],
                 [7, 8, 9]])

print("First row:", arr3[0])
print("Second column:", arr3[:, 1])
print("Sub-matrix:\n", arr3[0:2, 1:3])
