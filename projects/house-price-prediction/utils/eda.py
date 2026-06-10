"""
===============================================================================
AI ALCHEMYHUB - EXPLORATORY DATA ANALYSIS MODULE
===============================================================================

PROJECT     : House Price Prediction
MODULE      : Utility Layer
FILE        : eda.py
AUTHOR      : AI ALCHEMYHUB
DATE        : 2026

-------------------------------------------------------------------------------
PURPOSE
-------------------------------------------------------------------------------
This module provides basic Exploratory Data Analysis (EDA) utilities for the
House Price Prediction project.

It helps to:
- Understand dataset structure
- Detect missing values
- Generate statistical summaries
- Compute correlations for numeric features

-------------------------------------------------------------------------------
USED BY
-------------------------------------------------------------------------------
- app.py (Streamlit dashboard)

===============================================================================
"""

import pandas as pd


def get_dataset_overview(df: pd.DataFrame) -> dict:
    """
    Generate a high-level overview of the dataset.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataset

    Returns
    -------
    dict
        Dictionary containing dataset insights
    """

    overview = {
        "shape": df.shape,
        "columns": list(df.columns),
        "missing_values": df.isnull().sum().to_dict(),
        "data_types": df.dtypes.astype(str).to_dict()
    }

    return overview


def get_numeric_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Return statistical summary of numeric columns.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataset

    Returns
    -------
    pd.DataFrame
        Describe() output for numeric features
    """

    return df.describe()


def get_correlation_matrix(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute correlation matrix for numeric features.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataset

    Returns
    -------
    pd.DataFrame
        Correlation matrix
    """

    numeric_df = df.select_dtypes(include=["int64", "float64"])
    return numeric_df.corr()