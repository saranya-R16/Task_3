import numpy as np

# =====================================
# TASK 1 - Creating Arrays
# =====================================

print("\n========== TASK 1: Creating Arrays ==========")

a = np.array([1, 2, 3, 4, 5])

zeros = np.zeros(5)
ones = np.ones((3, 3))
r = np.arange(0, 20, 2)
linsp = np.linspace(0, 1, 5)

rand = np.random.rand(4, 4)
randn = np.random.randn(4, 4)

random_matrix = np.random.randint(1, 101, size=(5, 5))

print("Array:\n", a)
print("\nZeros:\n", zeros)
print("\nOnes:\n", ones)
print("\nRange:\n", r)
print("\nLinspace:\n", linsp)
print("\nRandom Matrix:\n", random_matrix)

# =====================================
# TASK 2 - Array Properties
# =====================================

print("\n========== TASK 2: Array Properties ==========")

a = np.random.randint(1, 100, size=(4, 5))

print(a)

print("\nShape:", a.shape)
print("Dimensions:", a.ndim)
print("Size:", a.size)
print("Data Type:", a.dtype)
print("Item Size:", a.itemsize)

# =====================================
# TASK 3 - Indexing & Slicing
# =====================================

print("\n========== TASK 3: Indexing & Slicing ==========")

a = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(a)

print("\nElement at Row 0, Column 1:", a[0, 1])
print("Column 1:", a[:, 1])
print("Row 1:", a[1, :])

print("\nSub Matrix:")
print(a[0:2, 1:3])

print("\nValues Greater Than 50:")
print(a[a > 50])

# =====================================
# TASK 4 - Reshaping & Flattening
# =====================================

print("\n========== TASK 4: Reshaping & Flattening ==========")

a = np.arange(1, 13)

print("Original Array:")
print(a)

b = a.reshape(3, 4)
print("\nReshape 3x4:")
print(b)

c = a.reshape(2, 2, 3)
print("\n3D Array:")
print(c)

d = b.flatten()
print("\nFlatten:")
print(d)

e = b.T
print("\nTranspose:")
print(e)

# =====================================
# TASK 5 - Math Operations
# =====================================

print("\n========== TASK 5: Math Operations ==========")

a = np.array([1, 2, 3, 4])
b = np.array([10, 20, 30, 40])

print("Addition:", a + b)
print("Multiplication:", a * b)
print("Square:", a ** 2)
print("Square Root:", np.sqrt(b))
print("Natural Log:", np.log(b))

print("\nSum:", b.sum())
print("Mean:", b.mean())
print("Standard Deviation:", b.std())
print("Minimum:", b.min())
print("Maximum:", b.max())

# =====================================
# TASK 6 - Broadcasting
# =====================================

print("\n========== TASK 6: Broadcasting ==========")

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

row_vec = np.array([10, 20, 30])

result = matrix + row_vec

print(result)

# =====================================
# TASK 7 - Linear Algebra
# =====================================

print("\n========== TASK 7: Linear Algebra ==========")

A = np.array([
    [1, 2],
    [3, 4]
])

B = np.array([
    [5, 6],
    [7, 8]
])

print("Matrix Multiplication:")
print(np.dot(A, B))

print("\nUsing @ Operator:")
print(A @ B)

print("\nDeterminant:")
print(np.linalg.det(A))

print("\nInverse Matrix:")
print(np.linalg.inv(A))

# =====================================
# DAILY CHALLENGE - Student Score Analyzer
# =====================================

print("\n========== DAILY CHALLENGE ==========")

scores = np.random.randint(0, 101, size=(30, 5))

print("Student Scores:")
print(scores)

student_avg = scores.mean(axis=1)

top_student = np.argmax(student_avg)
lowest_student = np.argmin(student_avg)

above_75_all = np.sum(np.all(scores > 75, axis=1))

normalized_scores = (
    scores - scores.min()
) / (
    scores.max() - scores.min()
)

print("\nClass Average:", student_avg.mean())
print("Top Student Index:", top_student)
print("Lowest Student Index:", lowest_student)
print("Students Above 75 in All Subjects:", above_75_all)
print("Pass Rate:", (above_75_all / 30) * 100, "%")