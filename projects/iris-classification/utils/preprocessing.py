"""
===============================================================================
AI ALCHEMYHUB - Iris Classification Project
===============================================================================

MODULE      : preprocessing.py
PURPOSE     : Data preprocessing utilities for ML pipeline
AUTHOR      : AI ALCHEMYHUB
DATE        : 2026

-------------------------------------------------------------------------------
WHY THIS FILE EXISTS
-------------------------------------------------------------------------------
In real-world ML systems, raw data is NEVER directly fed into models.

This module handles:
- Feature separation
- Label encoding
- Train-test split preparation

-------------------------------------------------------------------------------
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder


# =============================================================================
# FUNCTION: split_features_labels
# =============================================================================
def split_features_labels(df: pd.DataFrame, target_column: str = "species"):
    """
    Splits dataset into features (X) and target (y).

    Parameters
    ----------
    df : pd.DataFrame
        Input dataset
    target_column : str
        Name of target column

    Returns
    -------
    X : pd.DataFrame
        Feature set
    y : pd.Series
        Target labels
    """

    X = df.drop(columns=[target_column])
    y = df[target_column]

    return X, y


# =============================================================================
# FUNCTION: encode_labels
# =============================================================================
def encode_labels(y: pd.Series):
    """
    Encodes categorical labels into numeric values.

    Example:
        setosa → 0
        versicolor → 1
        virginica → 2

    Returns:
        encoded labels + encoder object
    """

    encoder = LabelEncoder()
    y_encoded = encoder.fit_transform(y)

    return y_encoded, encoder


# =============================================================================
# FUNCTION: train_test_split_data
# =============================================================================
def train_test_split_data(X, y, test_size=0.2, random_state=42):
    """
    Splits dataset into training and testing sets.

    Parameters
    ----------
    X : Features
    y : Target
    test_size : float
    random_state : int

    Returns
    -------
    X_train, X_test, y_train, y_test
    """

    return train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y
    )
    
    