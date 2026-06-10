"""
AI ALCHEMYHUB: Module 1.3
Lab-1: Foundations of the AI Ecosystem
Objective: Download, clean, and visualize a real-world retail dataset.
"""

import subprocess
import os
import pandas as pd
import matplotlib.pyplot as plt

def download_data(url, filename):
    if not os.path.exists(filename):
        print(f"Downloading {filename}...")
        subprocess.run(["curl", "-o", filename, "-L", url], check=True)
    else:
        print(f"{filename} already exists. Skipping download.")

def run_lab():
    # Using a reliable URL for the UCI Online Retail dataset
    url = "https://raw.githubusercontent.com/scheckley/online-retail/master/data.csv"
    filename = "online_retail.csv"

    # --- 1. DATA ACQUISITION ---
    download_data(url, filename)

    # --- 2. DATA LOADING & CLEANING ---
    # The UCI dataset often requires ISO-8859-1 encoding
    df = pd.read_csv(filename, encoding='ISO-8859-1')
    
    # DEBUG: Print columns to verify the exact name
    print("Columns found in dataset:", df.columns.tolist())

    # Ensure we use the correct column name (sometimes it might have spaces)
    # The snippet confirms 'InvoiceDate' is the standard name.
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    
    # Filter out bad data
    df = df.dropna(subset=['UnitPrice', 'Quantity'])
    df['TotalRevenue'] = df['Quantity'] * df['UnitPrice']

    # --- 3. DATA AGGREGATION ---
    # Resample by Day
    df.set_index('InvoiceDate', inplace=True)
    daily_revenue = df['TotalRevenue'].resample('D').sum()

    # --- 4. VISUALIZATION ---
    plt.figure(figsize=(12, 6))
    plt.plot(daily_revenue.index, daily_revenue.values, color='teal')
    plt.title("E-Commerce Daily Revenue Trend")
    plt.xlabel("Date")
    plt.ylabel("Revenue")
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    run_lab()