import numpy as np

# Broadcasting in numpy
# ###
# Broadcasting in NumPy means:

# NumPy automatically adjusts arrays of different shapes so mathematical operations can be performed on them.

# It avoids writing loops manually.

# Array and scaler braodcasting
arr = np.array([1, 2, 3])
print(arr + 10)

matrix = np.array([[1,2, 3], [4, 5, 6]])
vector = np.array([1, 0, 1])
print(matrix + vector)


# Aggregation functions

matrix1 = np.array([[1,2, 3], [4, 5, 6]])
print("Sum: ", np.sum(matrix1)) # Total sum of all the elememts
print("Mean: ", np.mean(matrix1))
print("MaxMin: ", np.max(matrix1))
print("Min: ", np.min(matrix1))
print("Standard Deviation: ", np.std(matrix1))
print("Sum along/per row: ", np.sum(matrix1, axis=1)) # 1 axis is for row
print("Sum along/per column: ", np.sum(matrix1, axis=0)) # 0 axis is for column

# Boolean Indexing
arr = np.array([1, 2, 3, 4, 5, 6])
evens = arr[arr % 2 == 0]
print(evens)

arr[arr>3] = 0
print("modified array: ", arr)

## Random array
np.random.seed(42) # To have output same everytime we use seed
random_array = np.random.rand(3, 3)
print("Random Array:\n", random_array)

random_integers = np.random.randint(1, 10, size=(2,3))
print("Random Integers:\n", random_integers)

