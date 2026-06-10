"""
AI ALCHEMYHUB: Module 1.2
Lab Script: Pandas Foundations (Series & DataFrames)
Focus: Creation patterns, indexing, and fundamental selection methods.
Author: AI ALCHEMYHUB Instructor
Standards: PEP 8 Compliant, Verbose Documentation
"""

import pandas as pd
import numpy as np


def run_pandas_fundamentals():
    """
    Demonstrates core Pandas structures: Series and DataFrames.
    Covers creation from dictionaries, lists, and NumPy arrays,
    along with basic data inspection and selection.
    """

    # --- 1. PANDAS SERIES: THE 1D STRUCTURE ---
    # Creating a Series from a list
    s1 = pd.Series([10, 20, 30, 40], name='Score')
    # Creating a Series with a custom index
    s2 = pd.Series([100, 200, 300], index=['a', 'b', 'c'], name='Values')

    print("--- 1. Pandas Series ---")
    print(f"Series from List:\n{s1}")
    print(f"Series with Index:\n{s2}\n")

    # --- 2. PANDAS DATAFRAMES: THE 2D STRUCTURE ---
    # Creation Method A: From a Dictionary of Lists
    data_dict = {
        'ID': [101, 102, 103],
        'Name': ['Alice', 'Bob', 'Charlie'],
        'Dept': ['AI', 'Data', 'Cloud']
    }
    df1 = pd.DataFrame(data_dict)

    # Creation Method B: From a NumPy Array (Manual Index/Columns)
    arr = np.array([[1, 2], [3, 4], [5, 6]])
    df2 = pd.DataFrame(arr, columns=['A', 'B'], index=['r1', 'r2', 'r3'])

    print("--- 2. Pandas DataFrames ---")
    print(f"DataFrame from Dict:\n{df1}")
    print(f"DataFrame from NumPy:\n{df2}\n")

    # --- 3. BASIC INSPECTION ---
    # Using head, tail, and info to understand the schema
    print("--- 3. Inspection ---")
    print(f"DataFrame Info:")
    df1.info()
    print(f"\nFirst two rows:\n{df1.head(2)}\n")

    # --- 4. SELECTION & ACCESS ---
    # Column selection (Returns Series)
    names = df1['Name']
    # Row selection via .loc (label-based) and .iloc (integer-based)
    row_label = df2.loc['r1']
    row_int = df2.iloc[0]

    print("--- 4. Selection ---")
    print(f"Selected Column:\n{names}")
    print(f"Row by Label:\n{row_label}")
    print(f"Row by Index:\n{row_int}\n")

    # --- 5. BASIC OPERATIONS ---
    # Adding a new column
    df1['Active'] = True
    # Mathematical operation on a column
    df2['Sum'] = df2['A'] + df2['B']

    print("--- 5. Basic Operations ---")
    print(f"Updated DataFrame 1:\n{df1}")
    print(f"Updated DataFrame 2 (with math):\n{df2}")

    # Summary Statistics
    print("\nSummary Stats for df2:")
    print(df2.describe())

    print("\nPandas Fundamentals Lab Execution Complete: All operations successful.")


if __name__ == "__main__":
    run_pandas_fundamentals()

# Documentation Reference:
# 1. Series: Represents one column of a table; it has an index and data.
# 2. DataFrame: A collection of Series objects sharing the same index.
# 3. .loc: Used for selecting data by row/column labels.
# 4. .iloc: Used for selecting data by numeric integer positions.
# 5. .describe(): A powerful tool for getting quick statistical insights.
# This script forms the baseline for all data ingestion tasks in this course.

