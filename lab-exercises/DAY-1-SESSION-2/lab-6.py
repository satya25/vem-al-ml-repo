"""
AI ALCHEMYHUB: Module 1.2
Lab Script: Excel Data Ingestion
Focus: Loading multi-sheet Excel files from the root datasets folder.
Author: AI ALCHEMYHUB Instructor
Standards: PEP 8 Compliant, Verbose Documentation
"""
import pandas as pd
import os

def run_excel_lab():
    """
    Locates regional_report.xlsx at the root level and demonstrates
    loading individual sheets vs loading the entire workbook.
    """
    # 1. Get path to current script and navigate to root
    labs_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(os.path.dirname(labs_dir))
    
    # 2. Construct the absolute path
    file_path = os.path.join(root_dir, 'datasets', 'regional_report.xlsx')
    
    # Debug print for path verification
    print(f"DEBUG: Looking for Excel file at -> {file_path}")

    if not os.path.exists(file_path):
        print(f"Error: File not found at {file_path}")
        return

    # 3. Load a specific sheet
    try:
        df_north = pd.read_excel(file_path, sheet_name='North')
        print("\n--- Excel Lab: 'North' Sheet Loaded ---")
        print(df_north.head())
    except Exception as e:
        print(f"Error loading 'North' sheet: {e}")

    # 4. Load all sheets into a dictionary
    try:
        all_regions = pd.read_excel(file_path, sheet_name=None)
        print("\n--- Excel Lab: All Sheets Loaded ---")
        print(f"Regions found: {list(all_regions.keys())}")
    except Exception as e:
        print(f"Error loading workbook: {e}")

if __name__ == "__main__":
    run_excel_lab()