"""
File: lab-5-functions.py
Description: Lab Exercise for Module 1, Lecture 4 - Focus: Functions.
Covers: Function definition, arguments (args/kwargs), docstrings, and scope.
Author: AI ALCHEMYHUB
Date: 2026-05-29

This script explores modular programming in Python. Functions are the 
building blocks of clean, maintainable AI code. We demonstrate standard 
definitions, variable arguments, and the importance of type hinting.
"""

def train_model(model_name: str, epochs: int = 10, **hyperparams) -> str:
    """
    Simulates a model training function.
    
    Args:
        model_name (str): The name of the AI architecture.
        epochs (int): Number of training iterations.
        **hyperparams: Additional parameters (learning_rate, batch_size, etc.)
        
    Returns:
        str: A summary message of the training configuration.
    """
    summary = f"Training {model_name} for {epochs} epochs."
    
    if hyperparams:
        summary += " Hyperparameters: " + ", ".join(
            [f"{k}={v}" for k, v in hyperparams.items()]
        )
    return summary

def calculate_metrics(*args) -> float:
    """
    Calculates the average of any number of accuracy metrics passed.
    
    Args:
        *args: Variable number of float accuracy scores.
        
    Returns:
        float: The mean accuracy.
    """
    if not args:
        return 0.0
    return sum(args) / len(args)


if __name__ == "__main__":
    # 1. Standard Function Usage
    print(train_model("CNN", epochs=20, lr=0.01, batch_size=64))

    # 2. Variable Arguments
    accuracy = calculate_metrics(0.92, 0.95, 0.91, 0.98)
    print(f"Average Model Accuracy: {accuracy:.4f}")
    
    
    