import numpy as np

# Create two arrays
a = np.array([1, 2, 3, 4, 5])
b = np.array([5, 4, 3, 2, 1])

print("Array a:", a)
print("Array b:", b)

# Element-wise operations
print("\nAddition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)

# Scalar operations
print("\nMultiply by 2:", a * 2)

# Useful NumPy functions
print("\nMean of a:", np.mean(a))
print("Maximum of b:", np.max(b))
print("Square root of a:", np.sqrt(a))
