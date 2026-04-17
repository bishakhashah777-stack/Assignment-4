'''
This program creates a random NumPy array,
sorts it, and reshapes it into a matrix.
'''

import numpy as np

# Random array of size 12
arr = np.random.randint(1, 100, 12)

print("Original Array:", arr)

# Sorting
arr.sort()
print("Sorted Array:", arr)

# Reshaping into 3x4 matrix
matrix = arr.reshape(3, 4)

print("Reshaped Matrix (3x4):")
print(matrix)