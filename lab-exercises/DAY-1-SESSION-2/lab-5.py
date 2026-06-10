"""
AI ALCHEMYHUB: Module 1.2
Lab Script: CSV Data Ingestion
Focus: Robust path navigation (Root level datasets).
Author: AI ALCHEMYHUB Instructor
Standards: PEP 8 Compliant
"""
import pandas as pd
import os

def run_csv_lab():
    """
    Locates datasets at the root level (C:\Vemana-Inst-AI-ML-Training\datasets\)
    """
    # 1. Get path to current script (C:\Vemana-Inst-AI-ML-Training\module_1_2\labs\)
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 2. Go up TWO levels to reach the root (C:\Vemana-Inst-AI-ML-Training\)
    # First dirname goes to 'module_1_2', second goes to 'Vemana-Inst-AI-ML-Training'
    root_dir = os.path.dirname(os.path.dirname(current_dir))
    
    # 3. Join with the datasets folder at the root
    file_path = os.path.join(root_dir, 'datasets', 'sales_data.csv')
    
    # Debug print to confirm path
    print(f"DEBUG: Looking for file at -> {file_path}")

    if not os.path.exists(file_path):
        print(f"Error: File still not found at {file_path}")
        return

    # Load data
    df = pd.read_csv(file_path, parse_dates=['date'])
    
    print("\n--- CSV Lab: Data Loaded Successfully ---")
    print(df.info())
    print(df.head())

if __name__ == "__main__":
    run_csv_lab()