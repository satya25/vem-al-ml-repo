"""
===============================================================================
AI ALCHEMYHUB - DATA LOADER MODULE
===============================================================================

PROJECT     : House Price Prediction
MODULE      : Utility Layer
FILE        : data_loader.py
AUTHOR      : AI ALCHEMYHUB
DATE        : 2026

-------------------------------------------------------------------------------
PURPOSE
-------------------------------------------------------------------------------
This module is responsible for loading dataset files safely for the
House Price Prediction Streamlit application.

It ensures:
- Safe CSV loading
- Clear error handling
- Beginner-friendly structure (no complexity overload)

-------------------------------------------------------------------------------
DATASET USED
-------------------------------------------------------------------------------
Expected file location:
    data/housing_data.csv

===============================================================================
"""

import pandas as pd
import os


def load_csv(file_path: str) -> pd.DataFrame:
    """
    Load a CSV file into a Pandas DataFrame safely.

    Parameters
    ----------
    file_path : str
        Path to the CSV dataset

    Returns
    -------
    pd.DataFrame
        Loaded dataset if successful, otherwise empty DataFrame
    """

    if not os.path.exists(file_path):
        print(f"[ERROR] Dataset not found at: {file_path}")
        return pd.DataFrame()

    try:
        df = pd.read_csv(file_path)
        return df
    except Exception as e:
        print(f"[ERROR] Failed to load CSV: {e}")
        return pd.DataFrame()
        
        