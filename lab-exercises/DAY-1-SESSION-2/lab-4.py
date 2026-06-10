"""
AI ALCHEMYHUB: Module 1.2
Lab Script: Advanced Pandas Capabilities
Focus: Data cleaning, conditional filtering, grouping, and merging.
Author: AI ALCHEMYHUB Instructor
Standards: PEP 8 Compliant, Verbose Documentation
"""

import pandas as pd
import numpy as np


def run_advanced_pandas_features():
    """
    Demonstrates advanced Pandas techniques: handling missing data,
    filtering, grouping, and merging datasets.
    """

    # --- 1. HANDLING MISSING DATA ---
    data = {'A': [1, 2, np.nan, 4], 'B': [5, np.nan, np.nan, 8]}
    df = pd.DataFrame(data)

    # Filling missing values vs dropping them
    df_filled = df.fillna(0)
    df_dropped = df.dropna()

    print("--- 1. Missing Data ---")
    print(f"Original:\n{df}")
    print(f"Filled (0):\n{df_filled}")
    print(f"Dropped:\n{df_dropped}\n")

    # --- 2. CONDITIONAL FILTERING ---
    df_filter = pd.DataFrame({
        'Team': ['A', 'B', 'A', 'C'],
        'Score': [85, 92, 78, 95]
    })
    # Filtering with multiple conditions
    high_score = df_filter[(df_filter['Score'] > 80) & (df_filter['Team'] == 'A')]

    print("--- 2. Conditional Filtering ---")
    print(f"Filtered (Score > 80 & Team A):\n{high_score}\n")

    # --- 3. GROUPING AND AGGREGATION ---
    # Performing calculations on groups
    group_stats = df_filter.groupby('Team')['Score'].mean()

    print("--- 3. Grouping ---")
    print(f"Mean score per team:\n{group_stats}\n")

    # --- 4. MERGING DATAFRAMES ---
    df_left = pd.DataFrame({'Key': ['K0', 'K1'], 'Value_L': [1, 2]})
    df_right = pd.DataFrame({'Key': ['K0', 'K1'], 'Value_R': [3, 4]})
    
    # Inner join on 'Key'
    merged_df = pd.merge(df_left, df_right, on='Key')

    print("--- 4. Merging ---")
    print(f"Merged DataFrame:\n{merged_df}\n")

    # --- 5. APPLYING FUNCTIONS ---
    # Applying a custom function across a DataFrame
    df_app = pd.DataFrame({'Numbers': [1, 4, 9, 16]})
    df_app['Sqrt'] = df_app['Numbers'].apply(np.sqrt)

    print("--- 5. Apply Function ---")
    print(f"Computed Sqrt column:\n{df_app}\n")

    # --- 6. TIME SERIES BASICS ---
    dates = pd.date_range(start='2026-01-01', periods=3, freq='D')
    df_time = pd.DataFrame({'Date': dates, 'Value': [10, 20, 30]})
    df_time.set_index('Date', inplace=True)

    print("--- 6. Time Series ---")
    print(f"DataFrame with Datetime Index:\n{df_time}")

    print("\nAdvanced Pandas Lab Execution Complete: All features validated.")


if __name__ == "__main__":
    run_advanced_pandas_features()

# Documentation Reference:
# 1. fillna/dropna: Critical for data preprocessing in ML pipelines.
# 2. Boolean Masking: Fast, vectorized filtering without loops.
# 3. groupby: The standard for calculating metrics (e.g., avg sales per store).
# 4. merge: SQL-like capabilities for combining data from multiple sources.
# 5. .apply(): Allows Python function mapping for complex, non-vectorized operations.
# 6. DatetimeIndex: Necessary for time-series analysis (Digital Twins/Forecasting).
