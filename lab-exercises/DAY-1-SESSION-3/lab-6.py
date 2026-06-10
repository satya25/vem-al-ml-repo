#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
File: lab-6.py
Author: Satya Prakash Nigam
Date: June 2026
License: Proprietary / Educational Use Only

Description:
------------
This script demonstrates a TensorFlow classifier trained on the
scikit-learn `load_digits` dataset (8x8 grayscale images of digits).
It is served as a Panel dashboard with interactive controls for
epochs and batch size, and provides rich Matplotlib-based plots:

1. Training vs Validation Accuracy curve
2. Confusion Matrix heatmap

Features:
---------
- Suppresses TensorFlow and Python warnings for clean logs
- Responsive Bootstrap 5 layout (no scrollbars)
- Compact plots (4x3 inches) for better fit
- PEP8-compliant code style

Usage:
------
    $ panel serve lab-6.py --show --port 8580 2>nul

"""

import os
import warnings
import absl.logging
import numpy as np
import matplotlib.pyplot as plt
import panel as pn
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.metrics import confusion_matrix
import tensorflow as tf

# ----------------------------------------------------------------------
# Environment Setup
# ----------------------------------------------------------------------
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'   # Suppress TF INFO/WARN/ERROR logs
warnings.filterwarnings('ignore')          # Suppress Python warnings
absl.logging.set_verbosity(absl.logging.ERROR)  # Suppress absl startup logs
tf.config.set_visible_devices([], 'GPU')   # Suppress GPU availability messages

pn.extension(sizing_mode="stretch_width", design="bootstrap")

# ----------------------------------------------------------------------
# Data Preparation
# ----------------------------------------------------------------------
def load_data():
    """
    Load and preprocess the digits dataset.

    Returns
    -------
    tuple
        X_train, X_test, y_train, y_test, y_train_oh, y_test_oh
    """
    digits = load_digits()
    X, y = digits.data, digits.target
    X = X / 16.0  # Normalize pixel values (0–16 → 0–1)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    encoder = OneHotEncoder(sparse_output=False)
    y_train_oh = encoder.fit_transform(y_train.reshape(-1, 1))
    y_test_oh = encoder.transform(y_test.reshape(-1, 1))

    return X_train, X_test, y_train, y_test, y_train_oh, y_test_oh


X_train, X_test, y_train, y_test, y_train_oh, y_test_oh = load_data()

# ----------------------------------------------------------------------
# Model Definition
# ----------------------------------------------------------------------
def build_model():
    """
    Build and compile a simple feed-forward neural network.

    Returns
    -------
    tf.keras.Model
        Compiled TensorFlow model
    """
    model = tf.keras.models.Sequential([
        tf.keras.layers.Input(shape=(64,)),
        tf.keras.layers.Dense(64, activation="relu"),
        tf.keras.layers.Dense(32, activation="relu"),
        tf.keras.layers.Dense(10, activation="softmax")
    ])
    model.compile(
        optimizer="adam",
        loss="categorical_crossentropy",
        metrics=["accuracy"]
    )
    return model


model = build_model()

# ----------------------------------------------------------------------
# Panel Widgets and Panes
# ----------------------------------------------------------------------
epochs_slider = pn.widgets.IntSlider(name="Epochs", start=1, end=20, value=10)
batch_slider = pn.widgets.IntSlider(name="Batch Size", start=16, end=128, value=32)
train_button = pn.widgets.Button(name="Train Model", button_type="primary")

output_text = pn.pane.Markdown("### Ready to train")
plot_accuracy = pn.pane.Matplotlib(None, tight=True)
plot_confusion = pn.pane.Matplotlib(None, tight=True)

# ----------------------------------------------------------------------
# Training Callback
# ----------------------------------------------------------------------
def train_model(event):
    """
    Train the TensorFlow model and update Panel plots.

    Parameters
    ----------
    event : panel.event
        Trigger event from the Train button
    """
    output_text.object = "⏳ Training..."
    history = model.fit(
        X_train, y_train_oh,
        epochs=epochs_slider.value,
        batch_size=batch_slider.value,
        validation_split=0.1,
        verbose=0
    )
    _, acc = model.evaluate(X_test, y_test_oh, verbose=0)

    # Accuracy plot
    hist = history.history
    fig1, ax1 = plt.subplots(figsize=(4, 3))
    ax1.plot(hist['accuracy'], label='Train Accuracy')
    ax1.plot(hist['val_accuracy'], label='Validation Accuracy')
    ax1.set_title("Training Accuracy")
    ax1.legend()

    # Confusion matrix plot
    y_pred = np.argmax(model.predict(X_test), axis=1)
    cm = confusion_matrix(y_test, y_pred)
    fig2, ax2 = plt.subplots(figsize=(4, 3))
    im = ax2.imshow(cm, cmap="Blues")
    ax2.set_title("Confusion Matrix")
    plt.colorbar(im, ax=ax2, fraction=0.046, pad=0.04)

    output_text.object = f"✅ Test accuracy: {acc:.4f}"
    plot_accuracy.object = fig1
    plot_confusion.object = fig2


train_button.on_click(train_model)

# ----------------------------------------------------------------------
# Dashboard Layout
# ----------------------------------------------------------------------
dashboard = pn.Column(
    "## TensorFlow Digits Demo",
    pn.Row(epochs_slider, batch_slider, train_button),
    output_text,
    pn.Row(plot_accuracy, plot_confusion)
)

dashboard.servable()

"""

## 📘 Documentation: Understanding the Visuals

### 1. Training vs Validation Accuracy Curve
The **training vs validation accuracy curve** is a line plot that tracks how well the neural network learns over successive epochs.  

- **Training accuracy** shows how well the model fits the data it was trained on. It usually increases steadily as the model adjusts its weights.  
- **Validation accuracy** measures performance on unseen data (a held‑out subset of the training set). This is crucial because it indicates whether the model is generalizing or simply memorizing.  
- **Interpretation**:  
  - If both curves rise together and stabilize at a high level, the model is learning effectively.  
  - If training accuracy is high but validation accuracy stagnates or drops, the model is overfitting.  
  - If both remain low, the model is underfitting and may need more complexity or training time.  

This curve is a diagnostic tool: it helps learners see the balance between memorization and generalization, and understand how hyperparameters (epochs, batch size, architecture) affect learning.

---

### 2. Confusion Matrix Heatmap
The **confusion matrix heatmap** is a grid visualization that compares predicted labels against true labels.  

- **Rows** represent the actual classes (digits 0–9).  
- **Columns** represent the predicted classes.  
- **Diagonal cells** (top‑left to bottom‑right) show correct predictions. The brighter or higher the values here, the better the model.  
- **Off‑diagonal cells** show misclassifications — for example, if the digit “8” is often mistaken for “3,” that cell will light up.  
- **Interpretation**:  
  - A perfect classifier would produce a matrix with values only on the diagonal.  
  - Patterns in misclassifications reveal which digits are visually similar and harder for the model to distinguish.  
  - Teachers can use this to discuss model limitations and the importance of feature representation.  

The heatmap makes errors tangible: instead of just reporting accuracy, it shows *where* the model struggles, turning abstract numbers into actionable insights.

---

"""
