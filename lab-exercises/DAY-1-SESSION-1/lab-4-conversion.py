"""
File: lab-4-conversion.py
Description: Lab Exercise for Module 1, Lecture 3 - Focus: Data Structure Conversion.
Covers: Converting between Lists, Tuples, Sets, and Dictionaries.
Author: AI ALCHEMYHUB
Date: 2026-05-29

This script demonstrates how to cast data between different Python built-in 
data structures. This is a common requirement in data science when you need 
to remove duplicates (list -> set), make data read-only (list -> tuple), 
or structure raw data for lookup (list/tuple -> dict).
"""

def demonstrate_conversions():
    """
    Demonstrates common conversion patterns between Python data structures.
    """
    # 1. List to Set (Removing duplicates)
    raw_data = [1, 2, 2, 3, 3, 4]
    unique_data = set(raw_data)
    print(f"List to Set (removes duplicates): {unique_data}")

    # 2. List to Tuple (Ensuring immutability)
    dynamic_list = ["CNN", "ResNet", "Transformer"]
    fixed_tuple = tuple(dynamic_list)
    print(f"List to Tuple (immutable): {fixed_tuple}")

    # 3. Tuple/List to List/Tuple
    # Useful for modifying a constant record
    temp_list = list(fixed_tuple)
    temp_list.append("MobileNet")
    new_tuple = tuple(temp_list)
    print(f"Tuple to List and back: {new_tuple}")

    # 4. List of Tuples to Dictionary
    # Mapping pairs to a dictionary for fast lookups
    feature_pairs = [("lr", 0.01), ("batch", 32), ("epochs", 100)]
    config_dict = dict(feature_pairs)
    print(f"List of pairs to Dict: {config_dict}")

    # 5. Dictionary keys/values to List
    # Extracting specific data components
    keys_list = list(config_dict.keys())
    values_list = list(config_dict.values())
    print(f"Dict keys as List: {keys_list}")
    print(f"Dict values as List: {values_list}")


if __name__ == "__main__":
    # Execute the conversion demonstration
    demonstrate_conversions()
    
    
    