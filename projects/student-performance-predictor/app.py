"""
===============================================================================
AI ALCHEMYHUB - Student Performance Predictor
===============================================================================

PROJECT     : student-performance-predictor
MODULE      : Simple ML Demo (Regression)
AUTHOR      : AI ALCHEMYHUB
VERSION     : 1.2.0

PORT        : 7050 (RECOMMENDED)

===============================================================================

VERY IMPORTANT (READ CAREFULLY)
===============================================================================

This app is designed for COMPLETE BEGINNERS.

It will guide you like a teacher sitting next to you.

You do NOT need to know:
- Machine Learning
- Python
- Statistics

Just follow the steps on the screen.

===============================================================================

HOW TO RUN
===============================================================================

cd projects/student-performance-predictor
streamlit run app.py --server.port 7050

===============================================================================

WHAT THIS APP DOES
===============================================================================

It tries to predict a student's performance score based on inputs like:
- study hours
- attendance
- marks
- or other numeric features in dataset

===============================================================================
"""

import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

DATA_PATH = "data/student_perf.csv"

st.set_page_config(page_title="Student Performance Predictor", layout="centered")

st.title("🎓 Student Performance Predictor")

st.write(
    """
    👋 Hello!

    This is a simple AI app.

    👉 You will:
    1. Choose what you want to predict
    2. Train the AI model (just click a button)
    3. Enter student details
    4. Get prediction result

    💡 Don't worry — just follow steps one by one.
    """
)

# -----------------------------------------------------------------------------
# LOAD DATA
# -----------------------------------------------------------------------------
@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


df = load_data()

st.subheader("📊 Step 0: Your Dataset (Raw Data)")
st.dataframe(df.head())

df = df.dropna()

# -----------------------------------------------------------------------------
# STEP 1: TARGET SELECTION
# -----------------------------------------------------------------------------
st.subheader("🟡 Step 1: Choose What We Want to Predict")

st.write(
    """
    👉 Think like this:

    "What do you want the AI to guess?"

    Example:
    - Final score?
    - CGPA?
    - Exam marks?

    Select one below 👇
    """
)

target_col = st.selectbox("🎯 Select Target (What to Predict)", df.columns)

feature_cols = [c for c in df.columns if c != target_col]

X = df[feature_cols].select_dtypes(include=["int64", "float64"])
y = df[target_col]

if X.shape[1] == 0:
    st.error("❌ No numeric input features found in dataset.")
    st.stop()

# -----------------------------------------------------------------------------
# STEP 2: TRAIN MODEL
# -----------------------------------------------------------------------------
st.subheader("🟢 Step 2: Train the AI Model")

st.write(
    """
    👉 Click the button below.

    The AI will learn patterns from past student data.

    (This is called TRAINING)
    """
)

if "model" not in st.session_state:
    st.session_state.model = None

if st.button("🚀 Train Model"):

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = LinearRegression()
    model.fit(X_train, y_train)

    st.session_state.model = model

    st.success("✅ AI Model is now trained and ready!")

# -----------------------------------------------------------------------------
# STEP 3: INPUT SECTION
# -----------------------------------------------------------------------------
st.subheader("🔵 Step 3: Enter Student Details")

st.write(
    """
    👉 Now YOU provide student information.

    Move sliders / enter numbers carefully.

    Example:
    - How many hours did the student study?
    - What is attendance?
    - What are marks?
    """
)

user_input = {}

for col in X.columns:
    user_input[col] = st.number_input(
        f"✏️ Enter value for: {col}",
        value=float(X[col].mean())
    )

input_df = pd.DataFrame([user_input])

# -----------------------------------------------------------------------------
# STEP 4: PREDICTION
# -----------------------------------------------------------------------------
st.subheader("🔮 Step 4: Get Prediction")

st.write(
    """
    👉 This is the AI answer.

    It is NOT magic.

    It is a guess based on past data patterns.

    Higher number = better performance (usually)
    Lower number = weaker performance
    """
)

if st.button("📊 Predict Now"):

    if st.session_state.model is None:
        st.warning("⚠️ Please train the model first (Step 2).")
    else:
        prediction = st.session_state.model.predict(input_df)[0]

        st.success("🎯 Prediction Completed!")

        st.markdown(
            f"""
            ## 📌 Result: {prediction:.2f}

            ### 🧠 What this means:
            - This is the predicted performance score
            - It is based on similar past students
            - It is NOT 100% perfect, just an estimate

            ### 👍 Simple meaning:
            - Higher score → Better performance
            - Lower score → Needs improvement
            """
        )

# -----------------------------------------------------------------------------
# FOOTER
# -----------------------------------------------------------------------------
st.divider()
st.caption("AI ALCHEMYHUB | Beginner Friendly ML Demo | Student Performance Predictor")

