"""
File: lab-4-list.py
Description: Lab Exercise for Module 1, Lecture 3 - Focus: Lists.
Covers: List creation, indexing, slicing, mutation, and common list methods.
Author: AI ALCHEMYHUB
Date: 2026-05-29

This script provides hands-on practice with Python lists, demonstrating 
dynamic resizing, ordered access, and built-in list manipulation methods 
essential for data processing in AI pipelines.
"""

def demonstrate_lists():
    """
    Demonstrates list operations including indexing, slicing, modification,
    and common list methods.
    """
    # 1. Construction and Indexing
    pipeline_steps = ["data_load", "preprocessing", "training", "evaluation"]
    print(f"Initial list: {pipeline_steps}")
    print(f"First step: {pipeline_steps[0]}")
    print(f"Last step: {pipeline_steps[-1]}")

    # 2. Slicing
    # Extracting sub-lists
    sub_steps = pipeline_steps[1:3]
    print(f"Middle steps (slice): {sub_steps}")

    # 3. Mutation
    # Updating an element
    pipeline_steps[1] = "cleaning"
    print(f"Updated list: {pipeline_steps}")

    # 4. List Methods
    # Adding and Removing
    pipeline_steps.append("deployment")  # Add to end
    pipeline_steps.insert(0, "setup")   # Insert at start
    print(f"After append/insert: {pipeline_steps}")

    removed_item = pipeline_steps.pop(2) # Remove at index
    print(f"Removed item: {removed_item}")
    print(f"Final list: {pipeline_steps}")

    # 5. List Comprehension (Basic)
    # Creating a list of step lengths
    lengths = [len(step) for step in pipeline_steps]
    print(f"Length of each step: {lengths}")


if __name__ == "__main__":
    # Execute the list demonstration
    demonstrate_lists()