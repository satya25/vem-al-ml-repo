"""
File: lab-4-tuple.py
Description: Lab Exercise for Module 1, Lecture 3 - Focus: Tuples.
Covers: Tuple creation, indexing, immutability, and tuple unpacking.
Author: AI ALCHEMYHUB
Date: 2026-05-29

This script demonstrates the use of tuples for data integrity. Because tuples 
are immutable, they serve as excellent containers for fixed records or 
configuration parameters in AI models.
"""

def demonstrate_tuples():
    """
    Demonstrates tuple operations, highlighting the difference between 
    tuples and lists regarding mutability and unpacking.
    """
    # 1. Construction
    # Single element tuple requires a trailing comma
    model_config = ("CNN", 32, 0.001)
    single_val = (10,)
    print(f"Model Configuration: {model_config}")

    # 2. Indexing and Slicing
    # Works just like lists
    print(f"Model Architecture: {model_config[0]}")
    print(f"Hyperparameters: {model_config[1:]}")

    # 3. Immutability
    # The following line would raise a TypeError if uncommented:
    # model_config[0] = "RNN"
    print("Confirmed: Tuples cannot be modified after creation.")

    # 4. Tuple Unpacking
    # Elegant way to extract multiple values
    architecture, batch_size, learning_rate = model_config
    print(f"Extracted -> Arch: {architecture}, Batch: {batch_size}, LR: {learning_rate}")

    # 5. Tuple Methods (Count and Index)
    data = (10, 20, 20, 30)
    print(f"Count of 20: {data.count(20)}")
    print(f"Index of 30: {data.index(30)}")


if __name__ == "__main__":
    # Execute the tuple demonstration
    demonstrate_tuples()