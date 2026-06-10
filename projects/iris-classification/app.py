"""
===============================================================================
AI ALCHEMYHUB - Iris Classification Demo App
===============================================================================

PROJECT     : iris-classification
MODULE      : Day 3 - ML Basics (Classification)
AUTHOR      : AI ALCHEMYHUB
VERSION     : 1.1.0
PORT        : 7030 (MANDATORY)

-------------------------------------------------------------------------------
HOW TO RUN
-------------------------------------------------------------------------------
cd projects/iris-classification
streamlit run app.py --server.port 7030

-------------------------------------------------------------------------------
LEARNING GOALS
-------------------------------------------------------------------------------
- Load dataset using Pandas
- Train a simple ML model (Random Forest)
- Understand train/test split
- Perform live prediction
- Maintain feature schema consistency (IMPORTANT CONCEPT)

===============================================================================
"""

import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# -----------------------------------------------------------------------------
# CONFIG
# -----------------------------------------------------------------------------
DATA_PATH = "data/iris.csv"

st.set_page_config(
    page_title="Iris Classifier",
    layout="centered"
)

st.title("🌸 Iris Classification Demo App")
st.write("Beginner-friendly Machine Learning with Streamlit + Scikit-learn")

st.divider()

# -----------------------------------------------------------------------------
# STEP 1: LOAD DATA
# -----------------------------------------------------------------------------
st.subheader("1. Loading Dataset")

try:
    df = pd.read_csv(DATA_PATH)
    st.success("Dataset loaded successfully!")
    st.write("Shape:", df.shape)
    st.dataframe(df.head())

except Exception as e:
    st.error("Error loading dataset")
    st.write(str(e))
    st.stop()

# -----------------------------------------------------------------------------
# STEP 2: DATA INSIGHTS
# -----------------------------------------------------------------------------
st.subheader("2. Dataset Overview")

if st.checkbox("Show summary statistics"):
    st.write(df.describe())

if st.checkbox("Show missing values"):
    st.write(df.isnull().sum())

# -----------------------------------------------------------------------------
# STEP 3: SPLIT FEATURES & TARGET
# -----------------------------------------------------------------------------
st.subheader("3. Preparing Data")

X = df.iloc[:, :-1]
y = df.iloc[:, -1]

st.write("Features shape:", X.shape)
st.write("Target shape:", y.shape)

FEATURE_COLUMNS = X.columns  # IMPORTANT FIX (prevents sklearn warning)

# -----------------------------------------------------------------------------
# STEP 4: TRAIN MODEL
# -----------------------------------------------------------------------------
st.subheader("4. Model Training")

model = RandomForestClassifier(n_estimators=100, random_state=42)

if st.button("Train Model 🚀"):

    st.info("Training in progress...")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)

    st.success("Training completed!")
    st.metric("Model Accuracy", f"{acc * 100:.2f}%")

# -----------------------------------------------------------------------------
# STEP 5: LIVE PREDICTION
# -----------------------------------------------------------------------------
st.subheader("5. Live Prediction Demo")

st.write("Enter feature values:")

col1, col2 = st.columns(2)

with col1:
    f1 = st.number_input("Feature 1", value=5.1)
    f2 = st.number_input("Feature 2", value=3.5)

with col2:
    f3 = st.number_input("Feature 3", value=1.4)
    f4 = st.number_input("Feature 4", value=0.2)

if st.button("Predict 🌱"):

    # Re-train on full dataset for demo simplicity
    model.fit(X, y)

    # FIX: ensure feature names match training data
    input_df = pd.DataFrame(
        [[f1, f2, f3, f4]],
        columns=FEATURE_COLUMNS
    )

    prediction = model.predict(input_df)

    st.success(f"Predicted Class: {prediction[0]}")

# -----------------------------------------------------------------------------
# FOOTER
# -----------------------------------------------------------------------------
st.divider()
st.caption(
    "AI ALCHEMYHUB | Learning Mode Enabled | "
    "Schema-safe ML inference implemented"
)