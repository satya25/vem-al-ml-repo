"""
AI ALCHEMYHUB: Module 1.3
Lab-1: E-Commerce Revenue Analysis Dashboard
Focus: Utilizing Streamlit to build an interactive dashboard for 
       exploratory data analysis (EDA) of retail transactions.

Author: AI ALCHEMYHUB Instructor
Standards: PEP 8 Compliant, Verbose Documentation

Usage:
    $ streamlit run lab-1.py
    
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

# --- 1. CONFIGURATION ---
st.set_page_config(
    page_title="AI AlchemyHub - Retail Analysis",
    layout="wide"
)

# --- 2. DATA ACQUISITION & PROCESSING ---
@st.cache_data
def load_and_process_data():
    """
    Loads the retail dataset, cleans it, and calculates total revenue.
    
    Returns:
        pd.DataFrame: Processed DataFrame ready for analysis.
    """
    filename = "online_retail.csv"
    
    if not os.path.exists(filename):
        st.error(f"File '{filename}' not found. Please ensure it is in the working directory.")
        return None

    # Load with ISO-8859-1 encoding typical for UCI retail datasets
    df = pd.read_csv(filename, encoding='ISO-8859-1')
    
    # Data Cleaning
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    df = df.dropna(subset=['UnitPrice', 'Quantity', 'InvoiceDate'])
    df['TotalRevenue'] = df['Quantity'] * df['UnitPrice']
    
    return df

# --- 3. MAIN DASHBOARD LOGIC ---
def run_app():
    """
    Orchestrates the Streamlit dashboard layout and interactivity.
    """
    st.title("📊 E-Commerce Revenue Dashboard")
    st.markdown("""
    This dashboard provides an interactive view of daily revenue trends 
    derived from our online retail dataset. Use the sidebar to filter data 
    by country.
    """)

    data = load_and_process_data()
    
    if data is not None:
        # --- Sidebar Interactivity ---
        st.sidebar.header("Data Filters")
        countries = sorted(data['Country'].unique())
        selected_countries = st.sidebar.multiselect(
            "Select Countries to Analyze:",
            options=countries,
            default=countries[:3]
        )

        # Filtering logic
        filtered_df = data[data['Country'].isin(selected_countries)]
        daily_revenue = filtered_df.groupby('InvoiceDate')['TotalRevenue'].sum()

        # --- Visualization ---
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.plot(daily_revenue.index, daily_revenue.values, 
                color='teal', linewidth=2)
        ax.set_title("Daily Revenue Trend", fontsize=14)
        ax.set_xlabel("Date")
        ax.set_ylabel("Total Revenue ($)")
        ax.grid(True, linestyle='--', alpha=0.6)
        
        st.pyplot(fig)

        # --- Data Preview ---
        if st.checkbox("Show Raw Data Preview"):
            st.write(filtered_df.head(10))

if __name__ == "__main__":
    run_app()

# Documentation Reference:
# 1. @st.cache_data: Ensures the CSV is only processed once, improving app speed.
# 2. st.set_page_config: Configures the browser tab and layout.
# 3. st.sidebar: Provides a clean container for user-controlled filtering.
# 4. PEP 8: Adheres to standard indentation and naming conventions.