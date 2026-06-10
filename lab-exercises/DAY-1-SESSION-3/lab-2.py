"""
AI ALCHEMYHUB: Module 1.3
Lab-2: Feature Engineering & Statistical Insight
Focus: Extracting time-based features from raw timestamps to uncover 
       behavioral patterns in retail data.

Author: AI ALCHEMYHUB Instructor
Standards: PEP 8 Compliant, Verbose Documentation

Usage:

  $ streamlit run lab-2.py --server.port 8502
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

# --- 1. DATA PROCESSING ---
@st.cache_data
def process_behavioral_data():
    """
    Loads raw e-commerce data, performs data cleaning, and engineers
    temporal features required for behavioral analysis.

    Returns:
        pd.DataFrame: A cleaned DataFrame containing 'Hour' and 
                      'DayOfWeek' features.
    """
    filename = "online_retail.csv"
    
    if not os.path.exists(filename):
        st.error(f"Data file '{filename}' not found.")
        return pd.DataFrame()

    df = pd.read_csv(filename, encoding='ISO-8859-1')
    
    # Preprocessing
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    df = df.dropna(subset=['UnitPrice', 'Quantity', 'InvoiceDate'])
    df['TotalRevenue'] = df['Quantity'] * df['UnitPrice']
    
    # Feature Engineering
    df['Hour'] = df['InvoiceDate'].dt.hour
    df['DayOfWeek'] = df['InvoiceDate'].dt.day_name()
    
    return df

# --- 2. DASHBOARD LAYOUT ---
def run_app():
    """
    Orchestrates the Streamlit dashboard layout, calculates statistical 
    aggregations, and renders visualizations.
    """
    st.set_page_config(page_title="Customer Insights", layout="wide")
    st.title("📈 Customer Behavioral Insights")
    st.markdown("Analyzing shopping patterns by hour and day of the week.")

    data = process_behavioral_data()
    
    if data.empty:
        return

    # Statistical Aggregation
    hourly_trend = data.groupby('Hour')['TotalRevenue'].mean()
    day_order = [
        'Monday', 'Tuesday', 'Wednesday', 
        'Thursday', 'Friday', 'Saturday', 'Sunday'
    ]
    day_trend = data.groupby('DayOfWeek')['TotalRevenue'].mean().reindex(day_order)

    # UI Layout
    st.subheader("Peak Shopping Times")
    col1, col2 = st.columns(2)

    # Visualization 1: Hourly Revenue
    with col1:
        st.write("Average Revenue by Hour")
        fig1, ax1 = plt.subplots(figsize=(6, 4))
        hourly_trend.plot(kind='bar', ax=ax1, color='orange', edgecolor='black')
        ax1.set_ylabel("Avg Revenue ($)")
        st.pyplot(fig1)

    # Visualization 2: Weekly Revenue
    with col2:
        st.write("Average Revenue by Day")
        fig2, ax2 = plt.subplots(figsize=(6, 4))
        day_trend.plot(kind='bar', ax=ax2, color='purple', edgecolor='black')
        ax2.set_ylabel("Avg Revenue ($)")
        st.pyplot(fig2)


if __name__ == "__main__":
    run_app()

# Documentation Reference:
# 1. Feature Engineering: Transforming raw timestamps into actionable categories.
# 2. Reindexing: Ensures categorical charts follow the logical day order.
# 3. Port Configuration: Run with 'streamlit run lab-2.py --server.port 8502'