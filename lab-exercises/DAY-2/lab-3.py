"""
Lab 3: Panel Dashboard for Titanic Dataset
------------------------------------------
This Panel app demonstrates:
1. Dataset overview with summary statistics and missing values.
2. Preprocessing controls for imputation, dropping Cabin, and scaling.
3. Visualization tab with histograms, scatter plots, and box plots.
4. Clear axis labels and legends for all plots.

Author: AI ALCHEMYHUB
Date: June 3, 2026

# Problem Statement

In this lab, students will build an interactive 
Panel dashboard to explore the Titanic dataset. The 
app will provide multiple tabs: Overview, Preprocessing, 
and Visualization. Users can inspect missing values, 
apply imputations, drop columns, scale features, and view
clear, labeled plots. The goal is to consolidate all 
preprocessing and visualization skills into a 
professional dashboard interface.

Usage:
 streamlit run labs/lab-3.py
 
""" 
 
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import pandas as pd
import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import MinMaxScaler, StandardScaler

# Load dataset
@st.cache_data
def load_dataset(path: str) -> pd.DataFrame:
    return pd.read_csv(path)

df = load_dataset("datasets/titanic.csv")

st.title("Lab 3: Titanic Dashboard")

# Tabs
tab1, tab2, tab3 = st.tabs(["📊 Overview", "🛠 Preprocessing", "📈 Visualization"])

# --- Tab 1: Overview ---
with tab1:
    st.header("Dataset Overview")
    st.dataframe(df.describe(include="all").astype(str))

    st.subheader("Missing Values")
    st.dataframe(df.isnull().sum().astype(str))

    st.subheader("Correlation Heatmap")
    fig, ax = plt.subplots()
    sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm", ax=ax)
    ax.set_title("Correlation Heatmap")
    st.pyplot(fig)


# --- Tab 2: Preprocessing ---
with tab2:
    st.header("Preprocessing Controls")

    age_strategy = st.selectbox("Impute Age using:", ["median", "mean"])
    embarked_strategy = st.selectbox("Impute Embarked using:", ["mode", "constant"])
    drop_cabin = st.checkbox("Drop Cabin column")
    feature = st.selectbox("Feature to scale:", ["Age", "Fare"])
    scaling_method = st.radio("Scaling Method:", ["Normalization", "Standardization"])

    # Apply imputations
    if age_strategy == "median":
        imputer = SimpleImputer(strategy="median")
    else:
        imputer = SimpleImputer(strategy="mean")
    df["Age"] = imputer.fit_transform(df[["Age"]])

    if embarked_strategy == "mode":
        mode_value = df["Embarked"].mode()[0]
        df["Embarked"] = df["Embarked"].fillna(mode_value)
    else:
        df["Embarked"] = df["Embarked"].fillna("Unknown")

    # Drop Cabin
    if drop_cabin and "Cabin" in df.columns:
        df = df.drop(columns=["Cabin"])
        st.info("Cabin column dropped.")

    # Scale feature
    if scaling_method == "Normalization":
        scaler = MinMaxScaler()
        df[feature] = scaler.fit_transform(df[[feature]])
        st.success(f"{feature} normalized to [0,1].")
    else:
        scaler = StandardScaler()
        df[feature] = scaler.fit_transform(df[[feature]])
        st.success(f"{feature} standardized (mean=0, std=1).")

    # Save cleaned dataset
    if st.button("Save Cleaned Dataset"):
        df.to_csv("datasets/titanic_clean_lab3.csv", index=False)
        st.success("Cleaned dataset saved as titanic_clean_lab3.csv")

# --- Tab 3: Visualization ---
with tab3:
    st.header("Feature Visualization")
    feature = st.selectbox("Select feature to visualize:", ["Age", "Fare", "SibSp", "Parch"])

    # Histogram
    st.subheader(f"Histogram of {feature}")
    fig1, ax1 = plt.subplots()
    sns.histplot(df[feature], kde=True, ax=ax1, color="skyblue", label=feature)
    ax1.set_xlabel(feature)
    ax1.set_ylabel("Count of passengers")
    ax1.legend(title="Feature")
    st.pyplot(fig1)

    # Scatter vs Survival
    st.subheader(f"{feature} vs Survival")
    fig2, ax2 = plt.subplots()
    sns.scatterplot(x=df[feature], y=df["Survived"], hue=df["Sex"], ax=ax2)
    ax2.set_xlabel(feature)
    ax2.set_ylabel("Survival (0 = No, 1 = Yes)")
    ax2.legend(title="Gender")
    st.pyplot(fig2)

    # Box plot by Class
    st.subheader(f"{feature} distribution by Class and Survival")
    fig3, ax3 = plt.subplots()
    sns.boxplot(x=df["Pclass"], y=df[feature], hue=df["Survived"], ax=ax3)
    ax3.set_xlabel("Passenger Class")
    ax3.set_ylabel(feature)
    ax3.legend(title="Survival")
    st.pyplot(fig3)

