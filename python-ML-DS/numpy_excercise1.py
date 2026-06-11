import numpy as np

a = np.arange(1, 6) #It will create an array of [1, 2, 3, 4, 5]
b = np.arange(6, 11)

print("Add : ", a + b)
print("Substract : ", a - b)
print("Multiply: ", a*b)
print("Divison: ", a / b)

# create a 3*3 matix and perform operations

# Create 3x3 matrix
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("Matrix:\n", matrix)

# Transpose
transpose = matrix.T
print("Transpose:\n", transpose)

another_matrix = np.array([[9, 8, 7], [6, 5, 4], [3, 2, 1]])
print("Addition:\n", another_matrix + matrix)
print("Multiplication:\n", another_matrix * matrix)


# write a program to normalize an array (scale value between 0 and 1)

import numpy as np

arr = np.array([10, 20, 30, 40, 50])

min_value = np.min(arr)
max_value = np.max(arr)

normalized_arr = (arr - min_value) / (max_value - min_value) # Formula for normalization

print("Original Array:")
print(arr)

print("\nNormalized Array:")
print(normalized_arr)