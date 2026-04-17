'''
This program creates a NumPy array and performs basic operations
such as finding sum, mean, largest and smallest values.
'''

import numpy as np

# Creating array
arr = np.array([10, 20, 30, 40, 50])

# a) Sum
total_sum = np.sum(arr)

# b) Mean
mean_value = np.mean(arr)

# c) Largest and smallest
max_value = np.max(arr)
min_value = np.min(arr)

# Output
print("Array:", arr)
print("Total Sum:", total_sum)
print("Mean:", mean_value)
print("Largest Value:", max_value)
print("Smallest Value:", min_value)