"""
File: lab-4-set.py
Description: Lab Exercise for Module 1, Lecture 3 - Focus: Sets.
Covers: Set construction, uniqueness, membership testing, and math operations.
Author: AI ALCHEMYHUB
Date: 2026-05-29

This script explores the power of sets in Python for handling unique 
data collections. Sets provide highly efficient membership testing 
and set-theoretic operations (union, intersection, difference).
"""

def demonstrate_sets():
    """
    Demonstrates set operations, emphasizing uniqueness, lack of order,
    and mathematical operations like intersection and union.
    """
    # 1. Construction and Uniqueness
    # Automatically removes duplicates
    raw_features = {"age", "income", "age", "location"}
    print(f"Unique features: {raw_features}")

    # 2. Adding and Removing
    features = {"age", "income"}
    features.add("gender")
    features.discard("age")
    print(f"Modified set: {features}")

    # 3. Membership Testing
    # Extremely fast (O(1) average time complexity)
    print(f"Is 'income' in set? {'income' in features}")

    # 4. Set Operations
    set_a = {1, 2, 3, 4}
    set_b = {3, 4, 5, 6}

    # Union: All unique elements from both
    print(f"Union: {set_a | set_b}")

    # Intersection: Common elements
    print(f"Intersection: {set_a & set_b}")

    # Difference: Elements in A but not in B
    print(f"Difference (A - B): {set_a - set_b}")


if __name__ == "__main__":
    # Execute the set demonstration
    demonstrate_sets()
    
    