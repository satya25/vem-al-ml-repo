"""
Lab 2: Interactive Data Cleaning and Feature Scaling
----------------------------------------------------
Streamlit app with:
1. Missing value inspection.
2. Imputation for Age and Embarked.
3. Dropping Cabin column.
4. Feature scaling (Normalization/Standardization).
5. Tabbed interface with:
   - Tab 1: Analytical dashboard of cleaned dataset.
   - Tab 2: Preprocessing controls.
   - Tab 3: Visualization.
 
Author: AI ALCHEMYHUB
Date: June 3, 2026

# Problem Statement

In this lab, students will build an interactive Streamlit app
to clean and scale the Titanic dataset. The app will allow 
users to inspect missing values, impute Age and Embarked 
interactively, drop the Cabin column, and apply 
normalization or standardization to selected features. 
Visualizations will update dynamically, helping students 
understand the impact of cleaning and scaling decisions.

"""  

import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import pandas as pd
import streamlit as st
from sklearn.preprocessing import MinMaxScaler, StandardScaler
from sklearn.impute import SimpleImputer
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
@st.cache_data
def load_dataset(path: str) -> pd.DataFrame:
    return pd.read_csv(path)

df = load_dataset("datasets/titanic.csv")

st.title("Lab 2: Interactive Data Cleaning and Feature Scaling")

# Tabs
tab1, tab2, tab3 = st.tabs(["📊 Dashboard", "🛠 Preprocessing", "📈 Visualization"])

# Tab 1: Analytical Dashboard
with tab1:
    st.header("Analytical Dashboard of Cleaned Dataset")
    st.write("Summary statistics and correlations after cleaning.")
    st.write(df.describe(include="all"))

    st.subheader("Correlation Heatmap")
    fig, ax = plt.subplots()
    sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm", ax=ax)
    st.pyplot(fig)

    st.subheader("Survival by Gender")
    fig, ax = plt.subplots()
    sns.countplot(x="Sex", hue="Survived", data=df, ax=ax)
    st.pyplot(fig)

# Tab 2: Preprocessing
with tab2:
    st.header("Preprocessing Controls")

    # Imputation options
    age_strategy = st.selectbox("Impute Age using:", ["median", "mean"])
    embarked_strategy = st.selectbox("Impute Embarked using:", ["mode", "constant"])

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

    st.success("Imputation applied successfully!")

    # Drop Cabin column
    if st.checkbox("Drop Cabin column"):
        if "Cabin" in df.columns:
            df = df.drop(columns=["Cabin"])
            st.info("Cabin column dropped.")

    # Scaling options
    feature = st.selectbox("Select feature to scale:", ["Age", "Fare"])
    scaling_method = st.radio("Choose scaling method:", ["Normalization", "Standardization"])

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
        df.to_csv("datasets/titanic_clean_streamlit.csv", index=False)
        st.success("Cleaned dataset saved as titanic_clean_streamlit.csv")

# Tab 3: Visualization
with tab3:
    st.header("Feature Visualization")

    # Allow selection of multiple numeric features
    feature = st.selectbox(
        "Select feature to visualize:",
        ["Age", "Fare", "SibSp", "Parch"]
    )

    st.write(f"Distribution of {feature} with clear axis labels")

    # Histogram with axis labels and legend
    fig, ax = plt.subplots()
    sns.histplot(df[feature], kde=True, ax=ax, color="skyblue", label=feature)
    ax.set_xlabel(feature)
    ax.set_ylabel("Count of passengers")
    ax.set_title(f"Histogram of {feature}")
    ax.legend(title="Feature")
    st.pyplot(fig)

    # Scatter plot against Survival for context
    st.write(f"Scatter plot of {feature} vs Survival")
    fig, ax = plt.subplots()
    sns.scatterplot(x=df[feature], y=df["Survived"], hue=df["Sex"], ax=ax)
    ax.set_xlabel(feature)
    ax.set_ylabel("Survival (0 = No, 1 = Yes)")
    ax.set_title(f"{feature} vs Survival")
    ax.legend(title="Gender")
    st.pyplot(fig)

    # Box plot for distribution by class
    st.write(f"Box plot of {feature} grouped by Passenger Class")
    fig, ax = plt.subplots()
    sns.boxplot(x=df["Pclass"], y=df[feature], hue=df["Survived"], ax=ax)
    ax.set_xlabel("Passenger Class")
    ax.set_ylabel(feature)
    ax.set_title(f"{feature} distribution by Class and Survival")
    ax.legend(title="Survival")
    st.pyplot(fig)


