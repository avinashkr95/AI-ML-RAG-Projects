import numpy as np

A = np.array([[1,2], [3,4]])
B = np.array([[5,6], [7,8]])

print("Addition:\n", A+B)

print("Substraction:\n", A-B)

# Scalar is a single number
c = 2 * A
print("Scalar Multiplicatio:\n", c)

# Rule First

# Multiply:Row of first matrix × Column of second matrix
result = np.dot(A, B)
print("Matrix Multiplication: \n", result)

# Identity Matrix

# Like number 1 in multiplication.
I = np.eye(5)
print("Identity Matrix: \n", I)

Z = np.zeros((2,3))
print("Zero Matrix:\n", Z)

D = np.diag([1,2,3])
print("Diagonal Matrix:\n",D)

#Create a matrix and vector
M = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
v = np.array([1, 0, -1])
# Matrix-vector multiplication 
result = np.dot(M, v)
print("Matrix-Vector Multiplication: \n", result)

# Identity Matrix
I = np.eye(3)
A = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("A X I:\n", np.dot(A, I))

# Diagboal and Zero Matrix
D = np.diag([1, 7, 9])
Z = np.zeros((3, 3))
print("Diagonal Matrix\n", D)
print("Zero Matrix\n", Z)

# 1. Compute Determinant and Inverse of a 2×2 Matrix
A = np.array([
    [4, 7],
    [2, 6]
])

# Determinant
det = np.linalg.det(A)

# Inverse
inverse = np.linalg.inv(A)

print("Determinant:")
print(det)

print("\nInverse:")
print(inverse)

## eigenvalues, eigenvectors
A = np.array([
    [2, 0],
    [0, 3]
])

eigenvalues, eigenvectors = np.linalg.eig(A)

print("Eigenvalues:")
print(eigenvalues)

print("\nEigenvectors:")
print(eigenvectors)

# Matrix Decomposition
A = np.array([
    [4, 3],
    [6, 3]
])

U, S, VT = np.linalg.svd(A) # U → left singular vectors
                            # s → singular values
                            # VT → right singular vectors
print(U)
print(S)
print(VT)

# Reconstruct
Sigma = np.zeros((2,2))
np.fill_diagonal(Sigma, S)

print("Sigma:\n", Sigma)

reconstructed = U @ Sigma @ VT

print("Reconstructed Matrix:\n", reconstructed)