"""
AI ALCHEMYHUB: Module 1.3
Lab-3: Advanced Exploratory Data Analysis & Visualization
Focus: Using Matplotlib and Seaborn to create high-level analytical dashboards.

Author: AI ALCHEMYHUB Instructor
Standards: PEP 8 Compliant

Usage:

  $ streamlit run lab-3.py --server.port 8505
"""

import warnings
# Ignore the specific future warning about inf_as_na
warnings.filterwarnings("ignore", category=FutureWarning, message=".*use_inf_as_na.*")

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os
# ... rest of your code

import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Initialize the Seaborn theme for a clean, consistent grid aesthetic across all plots.
sns.set_theme(style="whitegrid")

import numpy as np # Ensure numpy is imported

@st.cache_data
def get_data():
    """
    Loads the retail dataset, cleans it, and converts potential 
    infinite values to NaN to prevent Seaborn warnings.
    """
    filename = "online_retail.csv"
    
    if not os.path.exists(filename):
        st.error(f"Error: {filename} not found.")
        return pd.DataFrame()

    df = pd.read_csv(filename, encoding='ISO-8859-1')
    
    # Standard cleanup
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    df['TotalRevenue'] = df['Quantity'] * df['UnitPrice']
    
    # --- THE FIX: Convert Infinite values to NaN ---
    # This prevents the Seaborn/Pandas compatibility warning.
    df.replace([np.inf, -np.inf], np.nan, inplace=True)
    
    return df
    
def run_app():
    """
    Orchestrates the Streamlit dashboard layout. Creates a 2x3 grid 
    of complex visualizations to audit retail data performance.
    """
    # Configure the Streamlit page for a wide layout, providing more space 
    # for the multi-panel grid visualization.
    st.set_page_config(page_title="Advanced EDA", layout="wide")
    
    st.title("📊 Advanced E-Commerce Analytics")
    st.markdown("Perform a multi-dimensional audit of the dataset.")
    
    data = get_data()
    if data.empty:
        return

    # Create a large Matplotlib figure container to accommodate six subplots.
    fig = plt.figure(figsize=(18, 12))

    # 1. Distribution: Plot a histogram of TotalRevenue. We use .clip() to 
    # exclude extreme outliers that would flatten the visualization.
    ax1 = fig.add_subplot(2, 3, 1)
    sns.histplot(data['TotalRevenue'].clip(0, 1000), ax=ax1, kde=True, color='blue')
    ax1.set_title("Revenue Distribution (Capped at 1000)")

    # 2. Top Products: Group the data by product description to sum quantities, 
    # then isolate the top 10 products for a ranking visualization.
    ax2 = fig.add_subplot(2, 3, 2)
    top_prods = data.groupby('Description')['Quantity'].sum().nlargest(10)
    top_prods.plot(kind='barh', ax=ax2, color='green')
    ax2.set_title("Top 10 Products by Quantity Sold")

    # 3. Revenue Trend: Resample the daily data into weekly ('W') buckets to 
    # visualize long-term revenue performance.
    ax3 = fig.add_subplot(2, 3, 3)
    data.set_index('InvoiceDate')['TotalRevenue'].resample('W').sum().plot(ax=ax3, color='red')
    ax3.set_title("Weekly Revenue Trend")

    # 4. Correlation Heatmap: Display a matrix showing the Pearson correlation 
    # coefficient between numeric features to identify data relationships.
    ax4 = fig.add_subplot(2, 3, 4)
    sns.heatmap(data[['Quantity', 'UnitPrice', 'TotalRevenue']].corr(), annot=True, ax=ax4, cmap='coolwarm')
    ax4.set_title("Feature Correlation Heatmap")

    # 5. Revenue by Country: Identify the top 5 countries, then use a boxplot 
    # to compare the spread and median revenue per transaction across these markets.
    ax5 = fig.add_subplot(2, 3, 5)
    top_countries = data.groupby('Country')['TotalRevenue'].sum().nlargest(5).index
    sns.boxplot(data=data[data['Country'].isin(top_countries)], x='Country', y='TotalRevenue', ax=ax5)
    ax5.set_title("Revenue Variance by Top 5 Countries")

    # 6. Hourly Distribution: Extract the 'Hour' component from the timestamp 
    # to visualize the frequency of order placement throughout the day.
    ax6 = fig.add_subplot(2, 3, 6)
    data['Hour'] = data['InvoiceDate'].dt.hour
    sns.countplot(x='Hour', data=data, ax=ax6, palette='viridis')
    ax6.set_title("Order Frequency by Hour of Day")

    # Adjust layout to prevent overlapping labels and titles across subplots.
    plt.tight_layout()
    
    # Display the final composed figure in the Streamlit web application.
    st.pyplot(fig)

if __name__ == "__main__":
    run_app()
    
    
 
 
