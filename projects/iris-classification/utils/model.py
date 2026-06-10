"""
===============================================================================
AI ALCHEMYHUB - Iris Classification Project
===============================================================================

MODULE      : model.py
PURPOSE     : Machine Learning model training and prediction utilities
AUTHOR      : AI ALCHEMYHUB
DATE        : 2026

-------------------------------------------------------------------------------
WHY THIS FILE EXISTS
-------------------------------------------------------------------------------
This module isolates ML logic from UI (Streamlit app).

It provides:
- Model training
- Prediction interface
- Evaluation metrics

This separation is critical in real ML systems.

-------------------------------------------------------------------------------
"""

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report


# =============================================================================
# FUNCTION: build_model
# =============================================================================
def build_model():
    """
    Creates and returns a Logistic Regression model.

    Returns
    -------
    model : LogisticRegression
        Untrained ML model
    """

    model = LogisticRegression(
        max_iter=200,
        solver="lbfgs",
        multi_class="auto"
    )

    return model


# =============================================================================
# FUNCTION: train_model
# =============================================================================
def train_model(model, X_train, y_train):
    """
    Trains the ML model using training data.

    Parameters
    ----------
    model : sklearn model
        ML model instance
    X_train : array-like
        Training features
    y_train : array-like
        Training labels

    Returns
    -------
    model : trained model
    """

    model.fit(X_train, y_train)

    return model


# =============================================================================
# FUNCTION: evaluate_model
# =============================================================================
def evaluate_model(model, X_test, y_test):
    """
    Evaluates model performance.

    Returns accuracy score and classification report.
    """

    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred)

    return accuracy, report


# =============================================================================
# FUNCTION: predict_single
# =============================================================================
def predict_single(model, input_data):
    """
    Predicts class for a single input sample.

    Parameters
    ----------
    input_data : list or array
        Feature values in correct order

    Returns
    -------
    prediction : int
        Predicted class label
    """

    return model.predict([input_data])[0]