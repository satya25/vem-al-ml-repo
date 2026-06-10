"""
===============================================================================
DATA LOADER MODULE
===============================================================================

Purpose:
--------
Handles dataset loading for the EDA Streamlit application.

This module ensures:
- Safe CSV loading
- Simple error handling
- Beginner-friendly structure

Used in:
--------
app.py
===============================================================================
"""

import pandas as pd
import os


def load_csv(path: str) -> pd.DataFrame:
    """
    Load a CSV file safely.

    Parameters:
    -----------
    path : str
        Path to CSV file

    Returns:
    --------
    pd.DataFrame
        Loaded dataset or empty DataFrame if file not found
    """
    if not os.path.exists(path):
        print(f"[ERROR] File not found: {path}")
        return pd.DataFrame()

    return pd.read_csv(path)