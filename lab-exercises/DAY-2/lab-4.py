"""
Lab 1: Housing Dataset Regression Dashboard (Streamlit)
-------------------------------------------------------
This app demonstrates:
1. Dataset overview with summary statistics and missing values.
2. Preprocessing controls for imputation, scaling, and feature selection.
3. Visualization tab with histograms, scatter plots, and box plots.
4. Regression tab with model training and evaluation.

Author: AI ALCHEMYHUB
Date: June 3, 2026
"""
"""
Lab 1: Housing Dataset Regression Dashboard (Streamlit)
========================================================
This Streamlit app demonstrates supervised learning with regression using the Housing dataset.

Features:
---------
1. Overview Tab:
   - Summary statistics
   - Missing values report
   - Correlation heatmap

2. Preprocessing Tab:
   - Feature scaling (Normalization / Standardization)
   - Save cleaned dataset

3. Visualization Tab:
   - Histograms with clear axis labels
   - Scatter plots vs target variable
   - Box plots grouped by categorical features

4. Regression Tab:
   - Train/test split
   - Linear regression training
   - Evaluation metrics (MSE, R²)
   - Predicted vs Actual scatter plot

All charts include explicit X and Y axis labels and legends.
"""

import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import pandas as pd
import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import MinMaxScaler, StandardScaler

# ----------------------------
# Load dataset
# ----------------------------
@st.cache_data
def load_dataset(path: str) -> pd.DataFrame:
    """
    Load the Housing dataset from CSV.

    Parameters
    ----------
    path : str
        Path to the dataset file.

    Returns
    -------
    pd.DataFrame
        Loaded dataset as a pandas DataFrame.
    """
    return pd.read_csv(path)

# Adjust path depending on where you run Streamlit
df = load_dataset("housing_data.csv")

# ----------------------------
# Streamlit App Title
# ----------------------------
st.title("Lab 1: Housing Dataset Regression Dashboard")

# ----------------------------
# Tabs
# ----------------------------
tab1, tab2, tab3, tab4 = st.tabs(["📊 Overview", "🛠 Preprocessing", "📈 Visualization", "📉 Regression"])

# --- Tab 1: Overview ---
with tab1:
    st.header("Dataset Overview")

    st.subheader("Summary Statistics")
    st.dataframe(df.describe(include="all").astype(str))

    st.subheader("Missing Values Report")
    st.dataframe(df.isnull().sum().astype(str))

    st.subheader("Correlation Heatmap")
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm", ax=ax)
    ax.set_title("Correlation Heatmap of Numeric Features")
    st.pyplot(fig)

# --- Tab 2: Preprocessing ---
with tab2:
    st.header("Preprocessing Controls")

    feature_to_scale = st.selectbox("Select a numeric feature to scale:", df.select_dtypes(include="number").columns)
    scaling_method = st.radio("Scaling Method:", ["Normalization", "Standardization"])

    if scaling_method == "Normalization":
        scaler = MinMaxScaler()
        df[feature_to_scale] = scaler.fit_transform(df[[feature_to_scale]])
        st.success(f"{feature_to_scale} normalized to [0,1].")
    else:
        scaler = StandardScaler()
        df[feature_to_scale] = scaler.fit_transform(df[[feature_to_scale]])
        st.success(f"{feature_to_scale} standardized (mean=0, std=1).")

    if st.button("Save Cleaned Dataset"):
        df.to_csv("../datasets/housing_clean_lab1.csv", index=False)
        st.success("Cleaned dataset saved as housing_clean_lab1.csv")

# --- Tab 3: Visualization ---
with tab3:
    st.header("Feature Visualization")

    feature = st.selectbox("Select numeric feature to visualize:", df.select_dtypes(include="number").columns)

    # Histogram
    st.subheader(f"Histogram of {feature}")
    fig1, ax1 = plt.subplots(figsize=(8, 4))
    sns.histplot(df[feature], kde=True, ax=ax1, color="skyblue", label=feature)
    ax1.set_xlabel(f"{feature} values")
    ax1.set_ylabel("Frequency (count of records)")
    ax1.legend(title="Feature")
    st.pyplot(fig1)

    # Scatter vs target (if target column exists)
    if "MEDV" in df.columns:  # Boston Housing target
        st.subheader(f"Scatter Plot: {feature} vs MEDV")
        fig2, ax2 = plt.subplots(figsize=(8, 4))
        sns.scatterplot(x=df[feature], y=df["MEDV"], ax=ax2, color="darkgreen")
        ax2.set_xlabel(f"{feature} values")
        ax2.set_ylabel("MEDV (Target: Median Value of Homes)")
        ax2.set_title(f"{feature} vs MEDV")
        st.pyplot(fig2)

    # Box plot grouped by categorical feature (if available)
    categorical_cols = df.select_dtypes(include="object").columns
    if len(categorical_cols) > 0:
        group_col = st.selectbox("Select categorical feature for box plot:", categorical_cols)
        st.subheader(f"Box Plot: {feature} grouped by {group_col}")
        fig3, ax3 = plt.subplots(figsize=(8, 4))
        sns.boxplot(x=df[group_col], y=df[feature], ax=ax3)
        ax3.set_xlabel(group_col)
        ax3.set_ylabel(feature)
        ax3.set_title(f"{feature} distribution by {group_col}")
        st.pyplot(fig3)

# --- Tab 4: Regression ---
with tab4:
    st.header("Linear Regression")

    target = st.selectbox("Select target variable:", df.select_dtypes(include="number").columns)
    features = st.multiselect("Select features:", [col for col in df.select_dtypes(include="number").columns if col != target])

    if st.button("Train Model"):
        if not features:
            st.error("Please select at least one feature before training the model.")
        else:
            X = df[features]
            y = df[target]

            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

            model = LinearRegression()
            model.fit(X_train, y_train)
            y_pred = model.predict(X_test)

            mse = mean_squared_error(y_test, y_pred)
            r2 = r2_score(y_test, y_pred)

            st.success("Model trained successfully!")
            st.write(f"**Mean Squared Error (MSE):** {mse:.2f}")
            st.write(f"**R² Score:** {r2:.2f}")

            st.subheader("Predicted vs Actual Scatter Plot")
            fig4, ax4 = plt.subplots(figsize=(8, 4))
            sns.scatterplot(x=y_test, y=y_pred, ax=ax4, color="purple", label="Predictions")
            ax4.set_xlabel("Actual Target Values")
            ax4.set_ylabel("Predicted Target Values")
            ax4.set_title("Predicted vs Actual Values")
            ax4.legend()
            st.pyplot(fig4)
