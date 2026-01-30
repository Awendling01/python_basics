"""
Python Basics - NumPy for Numerical Computing
==============================================
Learn about NumPy, the foundation for numerical computing in Python.

Installation:
pip3 install numpy

NumPy is the foundation library for:
- Pandas (uses NumPy arrays internally)
- Scientific computing
- Machine learning
- Data analysis
"""

import numpy as np

# ============================================================================
# WHAT IS NUMPY?
# ============================================================================

print("--- What is NumPy? ---")
print("""
NumPy (Numerical Python) is the fundamental package for scientific computing.

Key features:
- Fast multi-dimensional arrays
- Mathematical functions
- Linear algebra operations
- Random number generation
- Much faster than Python lists for numerical operations

Why use NumPy?
- Speed: 10-100x faster than Python lists
- Memory efficient
- Convenient syntax for operations
- Foundation for Pandas, SciPy, scikit-learn, etc.
""")

print(f"NumPy version: {np.__version__}")

# ============================================================================
# CREATING ARRAYS
# ============================================================================

print("\n--- Creating NumPy Arrays ---")

# From Python list
arr1 = np.array([1, 2, 3, 4, 5])
print(f"1D array: {arr1}")
print(f"Type: {type(arr1)}")
print(f"Data type: {arr1.dtype}")

# 2D array (matrix)
arr2d = np.array([[1, 2, 3], [4, 5, 6]])
print(f"\n2D array:\n{arr2d}")
print(f"Shape: {arr2d.shape}")  # (rows, columns)

# Array of zeros
zeros = np.zeros((3, 4))
print(f"\nArray of zeros:\n{zeros}")

# Array of ones
ones = np.ones((2, 3))
print(f"\nArray of ones:\n{ones}")

# Empty array (faster, uninitialized)
empty = np.empty((2, 2))
print(f"\nEmpty array:\n{empty}")

# Array with range of values
range_arr = np.arange(0, 10, 2)  # start, stop, step
print(f"\nRange array: {range_arr}")

# Evenly spaced values
linspace = np.linspace(0, 1, 5)  # start, stop, number of points
print(f"Linspace array: {linspace}")

# Identity matrix
identity = np.eye(3)
print(f"\nIdentity matrix:\n{identity}")

# Array filled with specific value
full = np.full((2, 3), 7)
print(f"\nArray filled with 7:\n{full}")

# ============================================================================
# ARRAY ATTRIBUTES
# ============================================================================

print("\n--- Array Attributes ---")

arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
print(f"Array:\n{arr}")
print(f"\nShape: {arr.shape}")  # Dimensions
print(f"Size: {arr.size}")  # Total elements
print(f"Dimensions: {arr.ndim}")  # Number of dimensions
print(f"Data type: {arr.dtype}")  # Type of elements
print(f"Item size: {arr.itemsize} bytes")  # Size of each element
print(f"Total bytes: {arr.nbytes} bytes")  # Total memory

# ============================================================================
# ARRAY INDEXING AND SLICING
# ============================================================================

print("\n--- Array Indexing and Slicing ---")

arr = np.array([10, 20, 30, 40, 50])
print(f"Array: {arr}")
print(f"First element: {arr[0]}")
print(f"Last element: {arr[-1]}")
print(f"Slice [1:4]: {arr[1:4]}")

# 2D array indexing
arr2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(f"\n2D Array:\n{arr2d}")
print(f"Element at [1, 2]: {arr2d[1, 2]}")  # Row 1, Column 2
print(f"First row: {arr2d[0]}")
print(f"First column: {arr2d[:, 0]}")
print(f"Subarray:\n{arr2d[0:2, 1:3]}")

# Boolean indexing
arr = np.array([1, 2, 3, 4, 5, 6])
print(f"\nOriginal array: {arr}")
mask = arr > 3
print(f"Boolean mask (> 3): {mask}")
print(f"Filtered array: {arr[mask]}")
print(f"One line: {arr[arr > 3]}")

# ============================================================================
# ARRAY OPERATIONS
# ============================================================================

print("\n--- Array Operations ---")

# Element-wise operations (vectorized)
arr1 = np.array([1, 2, 3, 4])
arr2 = np.array([10, 20, 30, 40])

print(f"arr1: {arr1}")
print(f"arr2: {arr2}")
print(f"\nAddition: {arr1 + arr2}")
print(f"Subtraction: {arr1 - arr2}")
print(f"Multiplication: {arr1 * arr2}")
print(f"Division: {arr2 / arr1}")
print(f"Power: {arr1 ** 2}")

# Scalar operations
print(f"\narr1 * 10: {arr1 * 10}")
print(f"arr1 + 5: {arr1 + 5}")

# Universal functions (ufuncs)
arr = np.array([1, 4, 9, 16, 25])
print(f"\nArray: {arr}")
print(f"Square root: {np.sqrt(arr)}")
print(f"Exponential: {np.exp([1, 2, 3])}")
print(f"Logarithm: {np.log([1, 10, 100])}")

# Trigonometric functions
angles = np.array([0, np.pi/2, np.pi])
print(f"\nAngles: {angles}")
print(f"Sine: {np.sin(angles)}")
print(f"Cosine: {np.cos(angles)}")

# ============================================================================
# ARRAY AGGREGATIONS
# ============================================================================

print("\n--- Array Aggregations ---")

arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(f"Array:\n{arr}")

print(f"\nSum of all elements: {np.sum(arr)}")
print(f"Sum by rows (axis=1): {np.sum(arr, axis=1)}")
print(f"Sum by columns (axis=0): {np.sum(arr, axis=0)}")

print(f"\nMean: {np.mean(arr)}")
print(f"Median: {np.median(arr)}")
print(f"Standard deviation: {np.std(arr)}")
print(f"Variance: {np.var(arr)}")
print(f"Min: {np.min(arr)}")
print(f"Max: {np.max(arr)}")

# Cumulative operations
arr = np.array([1, 2, 3, 4, 5])
print(f"\nArray: {arr}")
print(f"Cumulative sum: {np.cumsum(arr)}")
print(f"Cumulative product: {np.cumprod(arr)}")

# ============================================================================
# ARRAY RESHAPING
# ============================================================================

print("\n--- Array Reshaping ---")

arr = np.arange(12)
print(f"Original array: {arr}")

# Reshape
reshaped = arr.reshape(3, 4)
print(f"\nReshaped to 3x4:\n{reshaped}")

reshaped = arr.reshape(2, 6)
print(f"\nReshaped to 2x6:\n{reshaped}")

# Flatten
arr2d = np.array([[1, 2, 3], [4, 5, 6]])
print(f"\n2D array:\n{arr2d}")
print(f"Flattened: {arr2d.flatten()}")
print(f"Ravel: {arr2d.ravel()}")  # Similar but returns view when possible

# Transpose
print(f"\nOriginal:\n{arr2d}")
print(f"Transposed:\n{arr2d.T}")

# Add dimension
arr1d = np.array([1, 2, 3])
print(f"\n1D array: {arr1d}, shape: {arr1d.shape}")
arr2d = arr1d[np.newaxis, :]
print(f"With new axis: {arr2d}, shape: {arr2d.shape}")

# ============================================================================
# COMBINING ARRAYS
# ============================================================================

print("\n--- Combining Arrays ---")

arr1 = np.array([[1, 2], [3, 4]])
arr2 = np.array([[5, 6], [7, 8]])

print(f"Array 1:\n{arr1}")
print(f"\nArray 2:\n{arr2}")

# Vertical stack (along rows)
vstacked = np.vstack([arr1, arr2])
print(f"\nVertical stack:\n{vstacked}")

# Horizontal stack (along columns)
hstacked = np.hstack([arr1, arr2])
print(f"\nHorizontal stack:\n{hstacked}")

# Concatenate with axis
concat_rows = np.concatenate([arr1, arr2], axis=0)
print(f"\nConcatenate along axis 0 (rows):\n{concat_rows}")

concat_cols = np.concatenate([arr1, arr2], axis=1)
print(f"\nConcatenate along axis 1 (columns):\n{concat_cols}")

# ============================================================================
# SPLITTING ARRAYS
# ============================================================================

print("\n--- Splitting Arrays ---")

arr = np.arange(12).reshape(4, 3)
print(f"Original array:\n{arr}")

# Horizontal split
split_h = np.hsplit(arr, 3)
print(f"\nHorizontal split into 3:")
for i, sub in enumerate(split_h):
    print(f"Part {i+1}:\n{sub}")

# Vertical split
split_v = np.vsplit(arr, 2)
print(f"\nVertical split into 2:")
for i, sub in enumerate(split_v):
    print(f"Part {i+1}:\n{sub}")

# ============================================================================
# RANDOM NUMBERS
# ============================================================================

print("\n--- Random Numbers ---")

# Set seed for reproducibility
np.random.seed(42)

# Random floats [0, 1)
random_floats = np.random.random(5)
print(f"Random floats: {random_floats}")

# Random integers
random_ints = np.random.randint(1, 100, size=10)
print(f"Random integers [1, 100): {random_ints}")

# Normal distribution
normal = np.random.randn(5)  # Mean=0, Std=1
print(f"Normal distribution: {normal}")

# Custom normal distribution
custom_normal = np.random.normal(loc=100, scale=15, size=5)  # Mean=100, Std=15
print(f"Custom normal (mean=100, std=15): {custom_normal}")

# Random choice
choices = np.random.choice(['A', 'B', 'C', 'D'], size=10)
print(f"Random choices: {choices}")

# Shuffle array
arr = np.arange(10)
print(f"\nOriginal: {arr}")
np.random.shuffle(arr)
print(f"Shuffled: {arr}")

# ============================================================================
# LINEAR ALGEBRA
# ============================================================================

print("\n--- Linear Algebra ---")

# Matrix multiplication
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print(f"Matrix A:\n{A}")
print(f"\nMatrix B:\n{B}")

# Dot product (matrix multiplication)
product = np.dot(A, B)
print(f"\nA · B (dot product):\n{product}")

# Alternative syntax (Python 3.5+)
product2 = A @ B
print(f"\nA @ B (matrix multiplication):\n{product2}")

# Determinant
det = np.linalg.det(A)
print(f"\nDeterminant of A: {det}")

# Inverse
inv = np.linalg.inv(A)
print(f"\nInverse of A:\n{inv}")

# Verify: A · A^(-1) = I
verify = np.dot(A, inv)
print(f"\nA · A^(-1) (should be identity):\n{verify}")

# Eigenvalues and eigenvectors
eigenvalues, eigenvectors = np.linalg.eig(A)
print(f"\nEigenvalues: {eigenvalues}")
print(f"Eigenvectors:\n{eigenvectors}")

# ============================================================================
# NUMPY WITH PANDAS
# ============================================================================

print("\n--- NumPy with Pandas ---")

import pandas as pd

# NumPy array to DataFrame
arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
df = pd.DataFrame(arr, columns=['A', 'B', 'C'])
print("NumPy array converted to DataFrame:")
print(df)

# DataFrame to NumPy array
arr_from_df = df.values
print(f"\nDataFrame converted to NumPy array:\n{arr_from_df}")

# Apply NumPy functions to DataFrame
df['Sum'] = np.sum(df.values, axis=1)
df['Mean'] = np.mean(df.values[:, :3], axis=1)
print(f"\nDataFrame with NumPy calculations:\n{df}")

# ============================================================================
# PERFORMANCE COMPARISON
# ============================================================================

print("\n--- Performance Comparison ---")

import time

# Create large list and array
size = 1000000
python_list = list(range(size))
numpy_array = np.arange(size)

# Time Python list operation
start = time.time()
result_list = [x * 2 for x in python_list]
list_time = time.time() - start

# Time NumPy array operation
start = time.time()
result_array = numpy_array * 2
numpy_time = time.time() - start

print(f"Size: {size:,} elements")
print(f"Python list time: {list_time:.4f} seconds")
print(f"NumPy array time: {numpy_time:.6f} seconds")
print(f"NumPy is {list_time/numpy_time:.1f}x faster!")

# ============================================================================
# PRACTICAL EXAMPLE: DATA ANALYSIS
# ============================================================================

print("\n" + "="*50)
print("PRACTICAL EXAMPLE: Statistical Analysis")
print("="*50)

# Simulate student test scores
np.random.seed(42)
num_students = 100
num_tests = 5

# Generate scores (60-100 range)
scores = np.random.randint(60, 101, size=(num_students, num_tests))

print(f"\nStudent scores (first 10 students):\n{scores[:10]}")

# Calculate statistics
mean_per_test = np.mean(scores, axis=0)
mean_per_student = np.mean(scores, axis=1)
overall_mean = np.mean(scores)

print(f"\nMean score per test: {mean_per_test}")
print(f"Overall mean: {overall_mean:.2f}")
print(f"Standard deviation: {np.std(scores):.2f}")
print(f"Minimum score: {np.min(scores)}")
print(f"Maximum score: {np.max(scores)}")

# Find top students
top_5_indices = np.argsort(mean_per_student)[-5:][::-1]
print(f"\nTop 5 students (indices): {top_5_indices}")
print(f"Their average scores: {mean_per_student[top_5_indices]}")

# Count students passing (>= 70 average)
passing = np.sum(mean_per_student >= 70)
print(f"\nStudents passing (avg >= 70): {passing}/{num_students}")

# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Array creation and manipulation
# TODO: Create a 5x5 array with random integers between 1 and 100
# Find the sum of each row and column

# Exercise 2: Temperature conversion
# TODO: Create an array of temperatures in Celsius: [0, 10, 20, 30, 40]
# Convert to Fahrenheit using vectorized operations

# Exercise 3: Matrix operations
# TODO: Create two 3x3 matrices
# Perform: addition, subtraction, element-wise multiplication, matrix multiplication

# Exercise 4: Statistical analysis
# TODO: Generate 1000 random numbers from normal distribution (mean=100, std=15)
# Calculate: mean, median, std dev, 25th and 75th percentiles

# Exercise 5: Boolean indexing
# TODO: Create array of 50 random integers (1-100)
# Extract: even numbers, numbers > 50, numbers between 30 and 70

# Exercise 6: Reshape and combine
# TODO: Create array [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
# Reshape to 3x4, then split into 3 separate arrays

# Exercise 7: Real-world application
# TODO: Simulate daily stock prices for 30 days (starting at $100)
# Random daily change between -5% and +5%
# Calculate: total return, max/min price, volatility (std dev)

print("\n" + "="*50)
print("NEXT STEPS FOR DATA ANALYSIS")
print("="*50)
print("""
Now that you know NumPy basics, combine it with Pandas:

1. Use NumPy arrays in Pandas DataFrames
2. Apply NumPy functions to DataFrame columns
3. Perform efficient numerical operations
4. Learn data visualization with Matplotlib
5. Explore statistical analysis with SciPy
6. Try machine learning with scikit-learn

NumPy + Pandas = Powerful Data Analysis! 🚀

Resources:
- NumPy Docs: https://numpy.org/doc/
- NumPy Quickstart: https://numpy.org/doc/stable/user/quickstart.html
- NumPy for Pandas users: https://pandas.pydata.org/docs/user_guide/basics.html#basics-binop
""")

print("\n✅ Great job learning NumPy! 📊")
