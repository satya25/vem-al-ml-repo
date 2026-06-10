"""
File: lab-7.py
Description: Lab Exercise for Module 1, Lecture 6 - Focus: OOP.
Covers: Classes, Inheritance, Encapsulation, and Polymorphism.
Author: AI ALCHEMYHUB
Date: 2026-05-29

This script demonstrates the four pillars of Object-Oriented Programming:
Abstraction, Encapsulation, Inheritance, and Polymorphism.
"""

class Model(object):
    """Base class representing a generic ML model."""
    def __init__(self, name: str):
        self.name = name  # Public attribute
        self.__status = "Initialized"  # Encapsulation (Private)

    def train(self):
        """Standard training method."""
        print(f"Training {self.name}...")
        self.__status = "Training"

    def get_status(self):
        return self.__status

class NeuralNet(Model):
    """Inheritance: NeuralNet inherits from Model."""
    def __init__(self, name: str, layers: int):
        super().__init__(name)
        self.layers = layers

    def train(self):
        """Polymorphism: Overriding the parent train method."""
        print(f"Training Neural Network '{self.name}' with {self.layers} layers.")

def run_pipeline():
    """Demonstrates polymorphism in action."""
    models = [Model("BaseLine"), NeuralNet("DeepNet", 5)]
    
    for model in models:
        model.train()  # Same call, different behavior
        print(f"Status: {model.get_status()}")

if __name__ == "__main__":
    run_pipeline()
    
    
    