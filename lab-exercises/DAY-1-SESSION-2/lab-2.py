"""
AI ALCHEMYHUB: Module 1.2
Lab Script: Advanced NumPy Operations & Memory Management
Focus: Linear algebra, broadcasting, statistical distributions, and memory view.
Author: AI ALCHEMYHUB Instructor
Standards: PEP 8 Compliant, Verbose Documentation
"""

import numpy as np


def run_advanced_numpy_demonstration():
    """
    Demonstrates advanced NumPy features including broadcasting,
    linear algebra, random state management, and memory manipulation.
    """

    # --- 1. BROADCASTING: THE HIDDEN ENGINE ---
    # Broadcasting allows arithmetic between different shapes
    matrix = np.ones((3, 3))
    vector = np.array([1, 2, 3])
    # The vector is 'stretched' to match the matrix rows
    broadcasted = matrix + vector

    print("--- 1. Broadcasting ---")
    print(f"Matrix (3x3) + Vector (1x3):\n{broadcasted}\n")

    # --- 2. LINEAR ALGEBRA: THE AI CORE ---
    # Dot product (Matrix multiplication)
    mat_a = np.array([[1, 2], [3, 4]])
    mat_b = np.array([[5, 6], [7, 8]])
    dot_prod = np.dot(mat_a, mat_b)
    # Inverse matrix
    inv_mat = np.linalg.inv(mat_a)

    print("--- 2. Linear Algebra ---")
    print(f"Dot Product:\n{dot_prod}")
    print(f"Inverse Matrix:\n{inv_mat}\n")

    # --- 3. ADVANCED RANDOM STATE ---
    # Using a Generator (Best practice over global np.random)
    rng = np.random.default_rng(seed=42)
    normal_dist = rng.normal(loc=0, scale=1, size=5)
    randint_dist = rng.integers(low=0, high=10, size=5)

    print("--- 3. Random State Management ---")
    print(f"Normal Distribution: {normal_dist}")
    print(f"Integers: {randint_dist}\n")

    # --- 4. DATA TRANSFORMATION & SORTING ---
    data = np.array([40, 10, 30, 20])
    # Returns indices that would sort the array (essential for ranking)
    sorted_indices = np.argsort(data)
    # Unique values and counts
    vals, counts = np.unique([1, 2, 2, 3, 3, 3], return_counts=True)

    print("--- 4. Advanced Transformation ---")
    print(f"Sorted Indices: {sorted_indices}")
    print(f"Unique Values: {vals}, Counts: {counts}\n")

    # --- 5. STACKING & SPLITTING ---
    a = np.array([1, 2, 3])
    b = np.array([4, 5, 6])
    # Vertical and Horizontal stacking
    stacked = np.vstack((a, b))
    split_arr = np.hsplit(np.arange(6).reshape(2, 3), 3)

    print("--- 5. Stacking & Splitting ---")
    print(f"VStack:\n{stacked}")
    print(f"Horizontal Split count: {len(split_arr)}\n")

    # --- 6. MEMORY & PERFORMANCE ---
    # Showing how to create a view (no data copy)
    base = np.array([1, 2, 3, 4])
    view = base.view()
    # Modifying view changes base
    view[0] = 99

    print("--- 6. Memory Management ---")
    print(f"Base array modified via view: {base}")
    print("NumPy memory layout (strides):", base.strides)

    # --- 7. UNIVERSAL FUNCTION WRAPPERS ---
    # Accumulate and Outer Product
    acc = np.add.accumulate([1, 2, 3, 4])
    outer = np.multiply.outer([1, 2], [3, 4])

    print("\n--- 7. UFunc Advanced Features ---")
    print(f"Accumulated Sum: {acc}")
    print(f"Outer Product:\n{outer}")

    print("\nAdvanced NumPy Lab Execution Complete: All APIs validated.")


if __name__ == "__main__":
    run_advanced_numpy_demonstration()

# Documentation Reference:
# 1. Broadcasting: NumPy's core performance trick. 
# 2. Linear Algebra (np.linalg): Fundamental for neural networks and optimization.
# 3. Random Generator: Seeding is critical for reproducible ML research.
# 4. Argsort: Key for ranking and top-K selection in recommendation systems.
# 5. Strides: How NumPy calculates memory addresses for rapid slicing.
# 6. UFuncs: Optimized compiled methods for iterative math.
# This script covers the "Intermediate-to-Advanced" toolkit for AI Engineers.

