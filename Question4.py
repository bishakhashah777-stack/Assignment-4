'''
This program takes two matrices and performs
addition, subtraction, and multiplication
after checking dimension compatibility.
'''

import numpy as np

# Input dimensions
r1 = int(input("Enter rows of Matrix 1: "))
c1 = int(input("Enter columns of Matrix 1: "))

r2 = int(input("Enter rows of Matrix 2: "))
c2 = int(input("Enter columns of Matrix 2: "))

# Input matrices
print("Enter elements of Matrix 1:")
m1 = np.array([[int(input()) for j in range(c1)] for i in range(r1)])

print("Enter elements of Matrix 2:")
m2 = np.array([[int(input()) for j in range(c2)] for i in range(r2)])

# Addition & Subtraction
if r1 == r2 and c1 == c2:
    print("Addition:\n", m1 + m2)
    print("Subtraction:\n", m1 - m2)
else:
    print("Addition/Subtraction not possible due to size mismatch")

# Multiplication
if c1 == r2:
    print("Multiplication:\n", np.dot(m1, m2))
else:
    print("Multiplication not possible due to size mismatch")