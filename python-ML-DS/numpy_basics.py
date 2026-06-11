import numpy as np

# Creating array
# Using array
arr = np.array([1, 2, 3, 4])
print(arr)

# Using Built-in Fucntions
zeros = np.zeros((3,3))
print(zeros)

ones = np.ones((2,4))
print(ones)


range_array = np.arange(1, 10, 2) # print 1 to 10 by sking every 2nd number
print(range_array)

linspace_array = np.linspace(0,1, 5) # It will give me array of 5 element from 0 to 1 ex: [0,0.25, 0.5, 0.75, 1]
print(linspace_array) 

# Reshape an array
arr1 = np.array([1,2 ,3, 4, 5, 6])
reshaped = arr1.reshape(3,2) # It will reshape the array into 3 by 2 matrix
print(reshaped)

arr2 = np.array([1, 2, 3])
expanded = arr2[:, np.newaxis] # It will give will element in new dimensions 
print(expanded)

# Mathematical operations
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(a+b) # [5 7 9]
print(a*b) # [ 4 10 18]

a1 = np.array([4, 16, 25])
print(np.sqrt(a1))
print(np.sum(a1))
print(np.mean(a1))
print(np.max(a1))

# 2D Array (Matrix)
matrix = np.array([
    [1, 2],
    [3, 4]
])

print(matrix)

# Array indexing, Slicing and Reshaping

#Indexing
arr3 = np.array([10, 20, 30, 40, 50, 60])
print(arr3[2])
print(arr[-1])

# Slcing 
print(arr3[1:4]) # print from 1 index to 3 index. 4 index will be excluded

print(arr3[:3]) # Till index 3 it wwill print. excluded 3rd index
print(arr3[3:]) # from index 3 it will print.
print(arr3[1:5:2]) # print from 1 index to 5 index by skipping every 2nd element

# Reshape
reshaped = arr3.reshape(2,3)
print(reshaped)