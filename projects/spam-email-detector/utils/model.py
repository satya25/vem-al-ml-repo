"""
===============================================================================
AI ALCHEMYHUB - Spam Email Detector
Module: Machine Learning Model (NLP Pipeline)
===============================================================================

PURPOSE:
This module builds the ML pipeline for spam detection:

1. Convert text → numeric features (Bag of Words)
2. Train a classifier (Naive Bayes)
3. Predict new messages using trained model + vectorizer

BEGINNER FOCUS:
We keep everything explicit so students understand:

- How text becomes numbers
- How ML models learn from labeled examples
- Why vectorizer must be reused during prediction

IMPORTANT RULE:
The model must ONLY train on clean (label, message) pairs.
===============================================================================
"""

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB


def train_model(X, y):
    """
    Train NLP classification model.

    Parameters:
    -----------
    X : list
        Email/message text data

    y : list
        Labels (spam / ham)

    Returns:
    --------
    model : trained classifier
    vectorizer : fitted CountVectorizer
    """

    # ---------------------------------------------------------------------
    # STEP 0: STRICT DATA CLEANING (SAFE + CONSISTENT)
    # ---------------------------------------------------------------------

    cleaned_X = []
    cleaned_y = []

    for text, label in zip(X, y):

        # ensure valid text and label
        if text is None or label is None:
            continue

        text = str(text).strip()
        label = str(label).strip().lower()

        # skip empty values
        if text == "" or label == "":
            continue

        # keep only valid classes
        if label not in ["spam", "ham"]:
            continue

        cleaned_X.append(text)
        cleaned_y.append(label)

    # ---------------------------------------------------------------------
    # STEP 1: VECTORIZE TEXT DATA
    # ---------------------------------------------------------------------
    vectorizer = CountVectorizer()
    X_vectorized = vectorizer.fit_transform(cleaned_X)

    # ---------------------------------------------------------------------
    # STEP 2: TRAIN MODEL
    # ---------------------------------------------------------------------
    model = MultinomialNB()
    model.fit(X_vectorized, cleaned_y)

    return model, vectorizer


def predict(model, vectorizer, text_list):
    """
    Predict spam/ham for new input messages.

    Parameters:
    -----------
    model : trained ML model
    vectorizer : fitted CountVectorizer
    text_list : list of strings

    Returns:
    --------
    list of predictions
    """

    text_list = [str(t) for t in text_list]

    X_input = vectorizer.transform(text_list)
    return model.predict(X_input)