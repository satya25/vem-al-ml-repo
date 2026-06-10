"""
File: lab-5-lambda-functions.py
Description: Lab Exercise for Module 1, Lecture 4 - Focus: Lambda Functions.
Covers: Lambda syntax, map, filter, and sorted with key functions.
Author: AI ALCHEMYHUB
Date: 2026-05-29

This script demonstrates 'anonymous' functions. Lambda functions are 
essential for inline data transformation and functional programming 
patterns that keep AI data pipelines concise.
"""

def demonstrate_lambdas():
    """
    Demonstrates functional programming patterns using lambda functions.
    """
    # 1. Basic Lambda
    square = lambda x: x ** 2
    print(f"Square of 5: {square(5)}")

    # 2. Using Lambda with map()
    # Apply a transformation to every item in a list
    data = [10, 20, 30, 40]
    normalized = list(map(lambda x: x / 100, data))
    print(f"Normalized Data: {normalized}")

    # 3. Using Lambda with filter()
    # Select items that meet a specific condition
    filtered = list(filter(lambda x: x > 20, data))
    print(f"Values > 20: {filtered}")

    # 4. Sorting with a Lambda key
    # Sorting a list of tuples based on a specific index
    models = [("ResNet", 92), ("MobileNet", 88), ("Transformer", 95)]
    sorted_models = sorted(models, key=lambda item: item[1], reverse=True)
    print(f"Sorted Models by Accuracy: {sorted_models}")


if __name__ == "__main__":
    # Execute the lambda demonstration
    demonstrate_lambdas()
    
    
    