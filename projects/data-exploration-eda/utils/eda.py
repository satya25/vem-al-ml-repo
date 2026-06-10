"""
===============================================================================
EDA UTILITIES MODULE
===============================================================================

Purpose:
--------
Provides basic exploratory data analysis helper functions.

Used in:
--------
Streamlit dashboard (app.py)
===============================================================================
"""

import pandas as pd


def get_summary(df: pd.DataFrame) -> dict:
    """
    Generate dataset summary.

    Parameters:
    -----------
    df : pd.DataFrame
        Input dataset

    Returns:
    --------
    dict
        Summary statistics of dataset
    """
    return {
        "shape": df.shape,
        "columns": list(df.columns),
        "missing_values": df.isnull().sum().to_dict(),
        "dtypes": df.dtypes.astype(str).to_dict(),
        "description": df.describe(include="all").to_dict()
    }