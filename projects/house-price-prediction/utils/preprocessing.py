"""
===============================================================================
AI ALCHEMYHUB - DATA PREPROCESSING MODULE
===============================================================================

PROJECT     : House Price Prediction
MODULE      : Utility Layer
FILE        : preprocessing.py
AUTHOR      : AI ALCHEMYHUB
DATE        : 2026

-------------------------------------------------------------------------------
PURPOSE
-------------------------------------------------------------------------------
This module handles basic data preprocessing operations required before
visualization or machine learning modeling.

It focuses on:
- Handling missing values
- Cleaning numeric data
- Preparing dataset for analysis

-------------------------------------------------------------------------------
USED BY
-------------------------------------------------------------------------------
- app.py (Streamlit dashboard)

===============================================================================
"""

import pandas as pd


def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Handle missing values in dataset using simple strategies.

    Strategy:
    ---------
    - Numeric columns → fill with mean
    - Categorical columns → fill with mode

    Parameters
    ----------
    df : pd.DataFrame
        Raw dataset

    Returns
    -------
    pd.DataFrame
        Cleaned dataset
    """
 
    df_cleaned = df.copy()

    for col in df_cleaned.columns:

        # numeric columns
        if df_cleaned[col].dtype in ["int64", "float64"]:
            df_cleaned[col] = df_cleaned[col].fillna(df_cleaned[col].mean())

        # categorical columns
        else:
            if df_cleaned[col].isna().any():
                df_cleaned[col] = df_cleaned[col].fillna(df_cleaned[col].mode()[0])

    return df_cleaned

def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove duplicate rows from dataset.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataset

    Returns
    -------
    pd.DataFrame
        Dataset without duplicates
    """

    return df.drop_duplicates()


def basic_feature_cleanup(df: pd.DataFrame) -> pd.DataFrame:
    """
    Perform basic feature cleanup operations.

    Steps:
    ------
    1. Remove duplicates
    2. Handle missing values

    Parameters
    ----------
    df : pd.DataFrame
        Raw dataset

    Returns
    -------
    pd.DataFrame
        Cleaned dataset
    """

    df = remove_duplicates(df)
    df = handle_missing_values(df)

    return df