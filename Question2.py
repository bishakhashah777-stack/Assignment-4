'''
This program takes at least 12 numbers from the user,
sorts them, and performs slicing operations.
'''

# Taking input
numbers = []

for i in range(12):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)

# Sorting
numbers.sort()

print("Sorted List:", numbers)

# Slicing
print("Elements from index 3 to 6:", numbers[3:6])
print("Elements from index 6 to 9:", numbers[6:9])
print("Elements from index 4 to 10:", numbers[4:10])