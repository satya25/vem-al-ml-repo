"""
File: lab-2.py
Description: Lab Exercise for Module 1, Lecture 2.
Covers: Loops (for, while), Range, Break, Continue, and List Comprehensions.
Author: AI ALCHEMYHUB
Date: 2026-05-29

This script demonstrates iterative control flow techniques in Python, 
including standard loops, controlling loop execution, and pythonic 
iteration with comprehensions.
"""

def demonstrate_loops():
    """
    Performs demonstrations of 'for' and 'while' loops, loop control
    mechanisms, and list comprehensions.
    """
    # 1. 'for' loop with range()
    print("--- For Loop (range) ---")
    for i in range(3):
        print(f"Iteration: {i}")

    # 2. 'while' loop
    print("\n--- While Loop ---")
    count = 0
    while count < 3:
        print(f"Count: {count}")
        count += 1

    # 3. Loop Control (break and continue)
    print("\n--- Loop Control (break/continue) ---")
    for i in range(5):
        if i == 2:
            continue  # Skip 2
        if i == 4:
            break     # Stop at 4
        print(f"Value: {i}")

    # 4. List Comprehension
    print("\n--- List Comprehension ---")
    squares = [x**2 for x in range(5)]
    print(f"Squares list: {squares}")

    # 5. Enumeration
    print("\n--- Enumerate ---")
    fruits = ["apple", "banana", "cherry"]
    for index, fruit in enumerate(fruits):
        print(f"Index {index}: {fruit}")


if __name__ == "__main__":
    # Execute the loop demonstration
    demonstrate_loops()