"""
===============================================================================
AI ALCHEMYHUB - HOUSE PRICE PREDICTION DASHBOARD
===============================================================================

PROJECT     : House Price Prediction (EDA + Preprocessing Demo)
MODULE      : Day 2 - Machine Learning Foundations
FILE        : app.py
AUTHOR      : AI ALCHEMYHUB
VERSION     : 2.0.0
DATE        : 2026

-------------------------------------------------------------------------------
RUN INSTRUCTIONS
-------------------------------------------------------------------------------

STEP 1:
    cd projects/house-price-prediction

STEP 2:
    streamlit run app.py --server.port 7020

STEP 3:
    Open browser:
    http://localhost:7020

-------------------------------------------------------------------------------
LEARNING OBJECTIVE
-------------------------------------------------------------------------------

This application demonstrates:
- Loading real-world housing dataset
- Data cleaning pipeline
- Exploratory Data Analysis (EDA)
- Correlation analysis
- Basic dataset interpretation for ML readiness

===============================================================================
"""

# =========================
# IMPORTS
# =========================
import streamlit as st
import pandas as pd

from utils.data_loader import load_csv
from utils.eda import (
    get_dataset_overview,
    get_numeric_summary,
    get_correlation_matrix
)
from utils.preprocessing import basic_feature_cleanup


# =========================
# CONFIGURATION
# =========================
DATA_PATH = "data/housing_data.csv"


# =========================
# STREAMLIT APP
# =========================
def main():
    """
    Main Streamlit application entry point.
    """

    st.set_page_config(
        page_title="House Price EDA Dashboard",
        layout="wide"
    )

    st.title("🏠 House Price Prediction - EDA Dashboard")
    st.markdown("Beginner-friendly ML pipeline visualization (No model training yet).")

    # =========================
    # LOAD DATA
    # =========================
    df = load_csv(DATA_PATH)

    if df.empty:
        st.error("Dataset could not be loaded. Check file path.")
        return

    # =========================
    # RAW DATA
    # =========================
    st.subheader("📌 Raw Dataset Preview")
    st.dataframe(df.head(10))

    # =========================
    # DATA OVERVIEW
    # =========================
    st.subheader("📊 Dataset Overview")
    overview = get_dataset_overview(df)

    col1, col2 = st.columns(2)

    with col1:
        st.write("Shape:", overview["shape"])
        st.write("Columns:", overview["columns"])

    with col2:
        st.write("Missing Values:")
        st.json(overview["missing_values"])

    # =========================
    # CLEANING DATA
    # =========================
    st.subheader("🧹 Data Cleaning (Preprocessing)")
    clean_df = basic_feature_cleanup(df)

    st.write("Cleaned Dataset Preview:")
    st.dataframe(clean_df.head(10))

    # =========================
    # STATISTICS
    # =========================
    st.subheader("📈 Statistical Summary")
    st.dataframe(get_numeric_summary(clean_df))

    # =========================
    # CORRELATION MATRIX
    # =========================
    st.subheader("🔗 Feature Correlation")

    corr = get_correlation_matrix(clean_df)

    if corr is not None and not corr.empty:
        st.dataframe(corr)

        st.markdown("### Heatmap (Simple)")
        st.dataframe(corr.style.background_gradient(cmap="coolwarm"))
    else:
        st.warning("Not enough numeric data for correlation analysis.")


# =========================
# ENTRY POINT
# =========================
if __name__ == "__main__":
    main()
    
    