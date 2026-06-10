"""
File: lab-4-dict.py
Description: Lab Exercise for Module 1, Lecture 3 - Focus: Dictionaries.
Covers: Dictionary construction, key-value access, mutation, and iteration.
Author: AI ALCHEMYHUB
Date: 2026-05-29

This script explores the power of Python dictionaries. Dictionaries utilize 
hash tables to provide O(1) average time complexity for lookups, making 
them the industry-standard structure for mapping data and storing 
configuration objects.
"""

def demonstrate_dictionaries():
    """
    Demonstrates dictionary operations including creation, retrieval,
    updating, and iterating over key-value pairs.
    """
    # 1. Construction
    # Dictionaries store data as key:value pairs
    model_config = {
        "model_name": "ResNet50",
        "learning_rate": 0.001,
        "epochs": 50
    }
    print(f"Dictionary: {model_config}")

    # 2. Accessing Data
    # Access via keys; using .get() is safer for missing keys
    print(f"Model Name: {model_config['model_name']}")
    print(f"Optimizer: {model_config.get('optimizer', 'Adam')}")  # Default value

    # 3. Mutation (Adding/Updating)
    model_config["learning_rate"] = 0.005  # Update
    model_config["batch_size"] = 32        # Add
    print(f"Updated Dict: {model_config}")

    # 4. Iterating over Dictionaries
    # .items() is the standard way to get key-value pairs
    print("\n--- Configuration Details ---")
    for key, value in model_config.items():
        print(f"{key}: {value}")

    # 5. Dictionary Comprehension
    # Example: Creating a new dict with updated values
    double_epochs = {k: v * 2 if k == "epochs" else v 
                     for k, v in model_config.items()}
    print(f"\nDoubled Epochs: {double_epochs}")


if __name__ == "__main__":
    # Execute the dictionary demonstration
    demonstrate_dictionaries()
    
    
    