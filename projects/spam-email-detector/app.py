"""
===============================================================================
AI ALCHEMYHUB - Spam Email Detector Demo App
===============================================================================

PROJECT     : spam-email-detector
MODULE      : Day 3 - NLP Basics (Text Classification)
AUTHOR      : AI ALCHEMYHUB
VERSION     : 1.1.0
PORT        : 7040 (MANDATORY)

-------------------------------------------------------------------------------
HOW TO RUN
-------------------------------------------------------------------------------
cd projects/spam-email-detector
streamlit run app.py --server.port 7040

-------------------------------------------------------------------------------
LEARNING GOALS
-------------------------------------------------------------------------------
- Load dataset using Pandas
- Understand text preprocessing for NLP
- Convert text to numeric features using CountVectorizer
- Train a Naive Bayes classification model
- Perform real-time spam prediction
- Understand full ML pipeline: Text → Features → Model → Prediction

-------------------------------------------------------------------------------
IMPORTANT CONCEPT
-------------------------------------------------------------------------------
This project demonstrates that:
"Machine Learning models cannot understand raw text directly —
 they require vectorization (numerical transformation first)."

===============================================================================
"""

import streamlit as st

from utils.data_loader import load_data
from utils.preprocessing import clean_text
from utils.model import train_model, predict

# -----------------------------------------------------------------------------
# CONFIGURATION
# -----------------------------------------------------------------------------
DATA_PATH = "data/spam_emails.csv"

st.set_page_config(
    page_title="Spam Email Detector",
    layout="centered"
)

st.title("📧 Spam Email Detector")
st.write("Simple NLP Classification using Machine Learning")

st.divider()

# -----------------------------------------------------------------------------
# LOAD DATA
# -----------------------------------------------------------------------------
st.subheader("1. Load Dataset")

df = load_data(DATA_PATH)

st.success("Dataset loaded successfully!")
st.dataframe(df.head())

# -----------------------------------------------------------------------------
# DATA PREPARATION (SAFE + FIXED)
# -----------------------------------------------------------------------------
st.subheader("2. Prepare Data")

# FIXED: always enforce correct schema
df = df.iloc[:, :2]
df.columns = ["label", "message"]

df["label"] = df["label"].astype(str).str.strip().str.lower()
df["message"] = df["message"].astype(str)

text_col = "message"
label_col = "label"

df[text_col] = df[text_col].apply(clean_text)

X = df[text_col].tolist()
y = df[label_col].tolist()

st.write("Text Column:", text_col)
st.write("Label Column:", label_col)
st.write("Label Distribution:", df[label_col].value_counts())

# -----------------------------------------------------------------------------
# MODEL TRAINING
# -----------------------------------------------------------------------------
st.subheader("3. Train Model")

model = None
vectorizer = None

if st.button("🚀 Train Model"):

    model, vectorizer = train_model(X, y)

    st.success("Model trained successfully!")

# -----------------------------------------------------------------------------
# PREDICTION SECTION
# -----------------------------------------------------------------------------
st.subheader("4. Test Your Email")

user_input = st.text_area("Enter email text below:")

if st.button("Predict"):

    if not user_input.strip():
        st.warning("Please enter email text")
    else:

        # Auto-train if not already trained
        if model is None or vectorizer is None:
            model, vectorizer = train_model(X, y)

        cleaned_input = clean_text(user_input)

        prediction = predict(model, vectorizer, [cleaned_input])

        st.success(f"Prediction: {prediction[0]}")

# -----------------------------------------------------------------------------
# FOOTER
# -----------------------------------------------------------------------------
st.divider()
st.caption("AI ALCHEMYHUB | Spam Detection NLP Project | Port 7040")



"""

    SPAM::
            Congratulations!!!

            You have won a FREE lottery worth $1,000,000.
            Click the link below immediately to claim your prize.

            Limited time offer!!! Act now!!!
            
            
    HAM / NOT A SPAM::
    
            Hi team,

                Please find attached the meeting notes from today’s discussion. Let me know if anything needs to be updated before Friday’s review.

            Regards,
            Satya
"""