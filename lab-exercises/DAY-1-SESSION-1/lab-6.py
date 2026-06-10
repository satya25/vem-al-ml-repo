"""
File: lab-6.py
Description: Lab Exercise for Module 1, Lecture 5 - Focus: File Handling.
Covers: Reading/Writing text files and CSV processing with context managers.
Author: AI ALCHEMYHUB
Date: 2026-05-29

This script demonstrates secure file handling practices in Python. 
We use the 'with' statement (context managers) to ensure resources are 
released correctly, and the 'csv' module for reliable data ingestion.
"""

import csv
import os

def demonstrate_file_handling():
    """
    Demonstrates reading/writing text files and CSV processing.
    """
    # 1. Text File Handling
    text_file = "logs.txt"
    with open(text_file, "w", encoding="utf-8") as f:
        f.write("Log Entry 1: System Initialized\n")
        f.write("Log Entry 2: Data Loaded Successfully\n")

    with open(text_file, "r", encoding="utf-8") as f:
        content = f.read()
        print("--- Text File Content ---")
        print(content)

    # 2. CSV File Handling
    csv_file = "data.csv"
    data = [
        ["Model", "Accuracy"],
        ["ResNet", 0.95],
        ["MobileNet", 0.88]
    ]

    # Writing to CSV
    with open(csv_file, "w", newline='', encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(data)

    # Reading CSV using DictReader
    print("--- CSV File Content ---")
    with open(csv_file, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(f"Model: {row['Model']}, Accuracy: {row['Accuracy']}")

    # Cleanup (optional)
    # os.remove(text_file)
    # os.remove(csv_file)


if __name__ == "__main__":
    demonstrate_file_handling()
    
    
    