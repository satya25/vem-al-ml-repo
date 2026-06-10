"""
===============================================================================
AI ALCHEMYHUB - Data Exploration & Visualization Lab
===============================================================================

PROJECT      : data-exploration-eda
MODULE       : Day 2 - Machine Learning Foundations (EDA)
AUTHOR       : AI ALCHEMYHUB
VERSION      : 2.0.0
DATE         : 2026

-------------------------------------------------------------------------------
IMPORTANT INSTRUCTION FOR STUDENTS
-------------------------------------------------------------------------------

THIS APPLICATION USES A FIXED DATASET.

DO NOT UPLOAD FILES.

DATASET LOCATION:
    data/student_perf.csv

-------------------------------------------------------------------------------
HOW TO RUN THIS APPLICATION
-------------------------------------------------------------------------------

STEP 1: Navigate to project folder
    cd projects/data-exploration-eda

STEP 2: Run Streamlit app on PORT 7010 ONLY
    streamlit run app.py --server.port 7010

STEP 3: Open browser
    http://localhost:7010

-------------------------------------------------------------------------------
LEARNING OBJECTIVE
-------------------------------------------------------------------------------
This application teaches:
- How to load real datasets
- How to analyze data structure
- How to detect missing values
- How to visualize correlations
- How to perform basic Exploratory Data Analysis (EDA)

===============================================================================
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from utils.eda import get_summary
from utils.data_loader import load_csv

# ---------------------------------------------------------------------------
# CONFIGURATION
# ---------------------------------------------------------------------------

def configure_app() -> None:
    """
    Configure Streamlit page settings.
    """
    st.set_page_config(
        page_title="EDA Lab - AI AlchemyHub",
        layout="wide"
    )


# ---------------------------------------------------------------------------
# DATA LOADING (FIXED DATASET)
# ---------------------------------------------------------------------------

def load_dataset() -> pd.DataFrame:
    """
    Load the fixed dataset for this project.

    Returns:
        pd.DataFrame: Student performance dataset
    """
    file_path = "data/student_perf.csv"
    df = pd.read_csv(file_path)
    return df


# ---------------------------------------------------------------------------
# UI COMPONENTS
# ---------------------------------------------------------------------------

def render_header() -> None:
    """
    Render application header section.
    """
    st.title("📊 Data Exploration & Visualization Lab")
    st.markdown(
        """
        This app performs **Exploratory Data Analysis (EDA)** on a fixed dataset.
        You will learn how data is analyzed before building ML models.
        """
    )


def render_data_preview(df: pd.DataFrame) -> None:
    """
    Display dataset preview.

    Args:
        df (pd.DataFrame): Dataset
    """
    st.subheader("📌 Dataset Preview")
    st.dataframe(df.head())


def render_summary(df: pd.DataFrame) -> None:
    """
    Show dataset summary statistics.
    """
    st.subheader("📊 Dataset Summary")

    summary = get_summary(df)
    st.json(summary)


def render_missing_values(df: pd.DataFrame) -> None:
    """
    Visualize missing values.
    """
    st.subheader("❗ Missing Values Analysis")

    missing = df.isnull().sum()
    st.bar_chart(missing)


def render_correlation_heatmap(df: pd.DataFrame) -> None:
    """
    Display correlation heatmap.
    """
    st.subheader("📈 Correlation Heatmap")

    numeric_df = df.select_dtypes(include=["number"])

    if numeric_df.shape[1] < 2:
        st.warning("Not enough numeric columns for correlation heatmap.")
        return

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", ax=ax)
    st.pyplot(fig)


# ---------------------------------------------------------------------------
# MAIN APPLICATION FLOW
# ---------------------------------------------------------------------------

def main() -> None:
    """
    Main execution function.
    """
    configure_app()
    render_header()

    # Load fixed dataset
    df = load_dataset()

    st.success("Dataset loaded successfully: student_perf.csv")

    render_data_preview(df)
    render_summary(df)
    render_missing_values(df)
    render_correlation_heatmap(df)


# Entry point
if __name__ == "__main__":
    main()
    
    