"""
===============================================================================
AI ALCHEMYHUB - Spam Email Detector
Module: Data Loader
===============================================================================

PURPOSE:
This module is responsible for loading the dataset from disk into a pandas
DataFrame so that it can be used for preprocessing and machine learning.

BEGINNER NOTE:
We keep this file simple and transparent so students clearly understand:

- Where data comes from (CSV/TSV file)
- How it is read into Python using pandas
- Why correct column structure is important for ML

IMPORTANT CONCEPT:
Machine Learning models depend completely on correctly structured data.
If columns are misread, the model will learn wrong patterns.
===============================================================================
"""

import pandas as pd


def load_data(file_path: str):
    """
    Load dataset from a file (supports both CSV and TSV formats).

    Parameters:
    -----------
    file_path : str
        Path to the dataset file.

    Returns:
    --------
    pd.DataFrame
        Cleaned dataset with standardized columns:
        - label   : spam / ham
        - message : email text
    """

    try:
        # ---------------------------------------------------------------------
        # STEP 1: Detect file format automatically
        # ---------------------------------------------------------------------
        # Many NLP datasets are tab-separated, not comma-separated.
        # We try TSV first, then fallback to CSV.
        # ---------------------------------------------------------------------

        try:
            data = pd.read_csv(file_path, sep="\t", header=None)
        except Exception:
            data = pd.read_csv(file_path, header=None)

        # ---------------------------------------------------------------------
        # STEP 2: Standardize column names
        # ---------------------------------------------------------------------
        # We assume dataset format:
        # Column 0 → label (spam/ham)
        # Column 1 → message text
        # ---------------------------------------------------------------------

        if data.shape[1] < 2:
            raise ValueError(
                "Dataset format invalid. Expected at least 2 columns: label and message."
            )

        data = data.iloc[:, :2]  # keep only first 2 columns safely
        data.columns = ["label", "message"]

        # ---------------------------------------------------------------------
        # STEP 3: Basic cleanup (important for ML stability)
        # ---------------------------------------------------------------------
        data["label"] = data["label"].astype(str).str.strip().str.lower()
        data["message"] = data["message"].astype(str).str.strip()

        return data

    except Exception as e:
        raise Exception(f"Error loading dataset: {str(e)}")