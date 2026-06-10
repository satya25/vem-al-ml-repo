"""
File: lab-1.py
Description: Lab Exercise for Module 1, Lecture 1.
Covers: Core Syntax, Variables, Constants, Data Types, and Conditionals.
Author: AI ALCHEMYHUB
Date: 2026-05-29

This script demonstrates fundamental Python concepts including variable 
assignment, usage of constants (by convention), checking data types, 
and implementing conditional logic (if-elif-else).
"""

def demonstrate_basics():
    """
    Performs basic demonstrations of Python syntax and control flow.
    """
    # 1. Variables and Constants
    # Convention: UPPER_CASE for constants
    PI = 3.14159
    user_name = "Satya"
    age = 20
    is_active = True

    print(f"User: {user_name}, Age: {age}, Active: {is_active}")
    print(f"Constant PI value: {PI}")

    # 2. Type Checking
    print(f"Type of user_name: {type(user_name)}")
    print(f"Type of age: {type(age)}")

    # 3. Conditional Logic
    # Implementing a simple grade evaluation system
    score = 85

    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    else:
        grade = "F"

    print(f"For a score of {score}, the grade is: {grade}")

    # 4. Logical Operators demonstration
    if age >= 18 and is_active:
        print("Status: Eligible for advanced AI training.")
    else:
        print("Status: Not eligible.")


if __name__ == "__main__":
    # Execute the core demonstration
    demonstrate_basics()
    
