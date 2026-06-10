"""
AI ALCHEMYHUB: Module 1.2
Lab Script: Comprehensive NumPy Array Manipulation
Focus: Creation patterns, multi-dimensional structures, and vector operations.
Author: AI ALCHEMYHUB Instructor
Standards: PEP 8 Compliant, Verbose Documentation
"""

import numpy as np


def run_numpy_demonstration():
    """
    Executes a series of NumPy array creation and manipulation techniques.
    Covers 1D, 2D, and 3D array creation and arithmetic operations.
    """

    # --- 1. ARRAY CREATION: 1D ---
    # Creating arrays from basic Python lists
    arr_1d_list = np.array([10, 20, 30, 40, 50])
    # Creating a range of values
    arr_1d_range = np.arange(0, 10, 2)
    # Creating evenly spaced values
    arr_1d_linspace = np.linspace(0, 1, 5)

    print("--- 1D Array Examples ---")
    print(f"List array: {arr_1d_list}")
    print(f"Range array: {arr_1d_range}")
    print(f"Linspace array: {arr_1d_linspace}\n")

    # --- 2. ARRAY CREATION: 2D ---
    # Creating a 2x3 matrix
    arr_2d = np.array([[1, 2, 3], [4, 5, 6]])
    # Creating an identity matrix
    arr_identity = np.eye(3)
    # Initializing with zeros or ones
    arr_zeros = np.zeros((3, 3))
    arr_ones = np.ones((2, 4))

    print("--- 2D Array Examples ---")
    print(f"2x3 Matrix:\n{arr_2d}")
    print(f"Identity Matrix:\n{arr_identity}")
    print(f"Zeros Matrix:\n{arr_zeros}\n")

    # --- 3. ARRAY CREATION: 3D ---
    # Creating a 3D structure (2 layers, 3 rows, 4 columns)
    arr_3d = np.zeros((2, 3, 4))
    arr_3d_full = np.full((2, 2, 2), 7)

    print("--- 3D Array Examples ---")
    print(f"3D Zero Array Shape: {arr_3d.shape}")
    print(f"3D Fill Array:\n{arr_3d_full}\n")

    # --- 4. ARRAY OPERATIONS ---
    # Reshaping
    reshaped_arr = np.arange(12).reshape(3, 4)
    # Transposing a 2D matrix
    transposed_arr = arr_2d.T

    # Element-wise operations
    sum_arr = arr_2d + 10
    mult_arr = arr_2d * 2
    sqrt_arr = np.sqrt(arr_2d)

    print("--- Array Operations ---")
    print(f"Reshaped (3x4):\n{reshaped_arr}")
    print(f"Transposed 2D:\n{transposed_arr}")
    print(f"Element-wise sum (+10):\n{sum_arr}")
    print(f"Element-wise sqrt:\n{sqrt_arr}\n")

    # --- 5. AGGREGATION & FILTERING ---
    # Statistical operations across axes
    matrix_data = np.random.randint(1, 100, (3, 3))
    mean_val = np.mean(matrix_data)
    row_sum = np.sum(matrix_data, axis=1)

    # Boolean Masking
    mask = matrix_data > 50
    filtered_data = matrix_data[mask]

    print("--- Aggregation & Filtering ---")
    print(f"Random Matrix:\n{matrix_data}")
    print(f"Mean value: {mean_val}")
    print(f"Sum per row: {row_sum}")
    print(f"Values > 50: {filtered_data}")

    # Final verification line
    print("\nNumPy Lab Execution Complete: All operations successful.")


if __name__ == "__main__":
    # Ensure code execution only when run directly
    run_numpy_demonstration()

# Documentation Reference:
# NumPy is designed for efficient memory handling.
# 1D arrays are stored as simple contiguous blocks.
# 2D/3D arrays maintain metadata about shape/strides for performance.
# Vectorization avoids explicit loops, which is the core of AI performance.
# All operations above utilize optimized C-code backends.
# Ensure environment requirements (NumPy 1.20+) are met.
# End of script.