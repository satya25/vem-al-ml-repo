"""
===============================================================================
AI ALCHEMYHUB - Iris Classification Project
===============================================================================

MODULE      : data_loader.py
PURPOSE     : Responsible for loading dataset in a clean, reusable manner
AUTHOR      : AI ALCHEMYHUB
DATE        : 2026

-------------------------------------------------------------------------------
WHY THIS FILE EXISTS
-------------------------------------------------------------------------------
In real ML systems, data loading is separated from business logic.

This module ensures:
- Clean dataset ingestion
- Reusability across experiments
- Separation of concerns (best practice)

-------------------------------------------------------------------------------
DATASET USED
-------------------------------------------------------------------------------
Expected path:
    data/iris.csv

-------------------------------------------------------------------------------
"""

import os
import pandas as pd


# =============================================================================
# FUNCTION: load_data
# =============================================================================
def load_data(file_path: str = "data/iris.csv") -> pd.DataFrame:
    """
    Loads the Iris dataset from a CSV file.

    Parameters
    ----------
    file_path : str
        Relative path to the dataset file.

    Returns
    -------
    pd.DataFrame
        Loaded dataset as a Pandas DataFrame.

    Raises
    ------
    FileNotFoundError
        If dataset is not found at specified path.
    """

    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"Dataset not found at path: {file_path}"
        )

    df = pd.read_csv(file_path)

    return df


# =============================================================================
# FUNCTION: preview_data
# =============================================================================
def preview_data(df: pd.DataFrame, rows: int = 5) -> pd.DataFrame:
    """
    Returns a preview of dataset rows.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataset
    rows : int
        Number of rows to display

    Returns
    -------
    pd.DataFrame
        Head of dataset
    """

    return df.head(rows)
    
    