#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
File: lab-7.py
Author: Satya Prakash Nigam
Date: June 2026
License: Proprietary / Educational Use Only

Description
-----------
This Panel dashboard demonstrates the Iris dataset workflow in three stages:
1. Exploratory Data Analysis (EDA) tab:
   - Tabular summary using Pandas
   - Graphical visualization with Matplotlib
2. Classification tab:
   - Train/test split
   - Decision Tree classifier
   - Accuracy score and confusion matrix heatmap
3. Playground tab:
   - Interactive input of petal/sepal values
   - Live prediction of Iris species
   - Sample images of Setosa, Versicolor, Virginica

Features
--------
- Local dataset (scikit-learn Iris) for instant execution
- Responsive Bootstrap 5 layout (no scrollbars)
- Compact plots (4x3 inches) for classroom clarity
- Interactive playground for student experimentation
- Species images for visual engagement
- PEP8-compliant code style with verbose docstrings
"""

import os
import warnings
import matplotlib.pyplot as plt
import panel as pn
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import confusion_matrix

# ----------------------------------------------------------------------
# Environment Setup
# ----------------------------------------------------------------------
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'   # Suppress TensorFlow INFO/WARN logs
warnings.filterwarnings('ignore')          # Suppress Python warnings

pn.extension(sizing_mode="stretch_width", design="bootstrap")

# ----------------------------------------------------------------------
# Data Preparation
# ----------------------------------------------------------------------
def load_data():
    """
    Load the Iris dataset locally from scikit-learn.

    Returns
    -------
    pd.DataFrame
        DataFrame containing features and target labels
    """
    iris = load_iris(as_frame=True)
    df = iris.frame
    return df


df = load_data()

# ----------------------------------------------------------------------
# EDA Tab
# ----------------------------------------------------------------------
def create_eda_tab():
    """
    Create the Exploratory Data Analysis tab.

    Returns
    -------
    pn.Column
        Panel layout with tabular and graphical EDA
    """
    summary_table = pn.pane.DataFrame(df.describe(), height=300)

    fig, ax = plt.subplots(figsize=(4, 3))
    ax.scatter(
        df["petal length (cm)"],
        df["petal width (cm)"],
        c=df["target"],
        cmap="viridis"
    )
    ax.set_xlabel("Petal Length (cm)")
    ax.set_ylabel("Petal Width (cm)")
    ax.set_title("Iris Scatter Plot")

    scatter_plot = pn.pane.Matplotlib(fig, tight=True)

    return pn.Column(
        "### Exploratory Data Analysis",
        "Below is a statistical summary and scatter plot of the Iris dataset.",
        summary_table,
        scatter_plot
    )

# ----------------------------------------------------------------------
# Classification Tab
# ----------------------------------------------------------------------
train_button = pn.widgets.Button(name="Train Classifier", button_type="primary")
output_text = pn.pane.Markdown("### Ready to train")
plot_confusion = pn.pane.Matplotlib(None, tight=True)

def train_model(event):
    """
    Train a Decision Tree classifier and update the confusion matrix plot.

    Parameters
    ----------
    event : panel.event
        Trigger event from the Train button
    """
    X = df.drop("target", axis=1)
    y = df["target"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    clf = DecisionTreeClassifier(max_depth=3, random_state=42)
    clf.fit(X_train, y_train)
    acc = clf.score(X_test, y_test)

    y_pred = clf.predict(X_test)
    cm = confusion_matrix(y_test, y_pred)
    fig, ax = plt.subplots(figsize=(4, 3))
    im = ax.imshow(cm, cmap="Blues")
    ax.set_title("Confusion Matrix")
    plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)

    output_text.object = f"✅ Test accuracy: {acc:.4f}"
    plot_confusion.object = fig


train_button.on_click(train_model)

def create_classification_tab():
    """
    Create the Classification tab.

    Returns
    -------
    pn.Column
        Panel layout with training controls and results
    """
    return pn.Column(
        "### Iris Classification",
        "Train a Decision Tree classifier and view accuracy + confusion matrix.",
        train_button,
        output_text,
        plot_confusion
    )

# ----------------------------------------------------------------------
# Playground Tab
# ----------------------------------------------------------------------
species_map = {0: "Setosa", 1: "Versicolor", 2: "Virginica"}

sepal_length = pn.widgets.FloatSlider(name="Sepal Length (cm)", start=4.0, end=8.0, step=0.1, value=5.1)
sepal_width = pn.widgets.FloatSlider(name="Sepal Width (cm)", start=2.0, end=4.5, step=0.1, value=3.5)
petal_length = pn.widgets.FloatSlider(name="Petal Length (cm)", start=1.0, end=7.0, step=0.1, value=1.4)
petal_width = pn.widgets.FloatSlider(name="Petal Width (cm)", start=0.1, end=2.5, step=0.1, value=0.2)

predict_button = pn.widgets.Button(name="Predict Species", button_type="success")
prediction_text = pn.pane.Markdown("### Awaiting input...")

def predict_species(event):
    """
    Predict Iris species based on user input values.

    Parameters
    ----------
    event : panel.event
        Trigger event from the Predict button
    """
    X = df.drop("target", axis=1)
    y = df["target"]

    clf = DecisionTreeClassifier(max_depth=3, random_state=42)
    clf.fit(X, y)

    sample = [[
        sepal_length.value,
        sepal_width.value,
        petal_length.value,
        petal_width.value
    ]]
    pred = clf.predict(sample)[0]
    prediction_text.object = f"🌸 Predicted Species: **{species_map[pred]}**"

predict_button.on_click(predict_species)

def create_playground_tab():
    """
    Create the Playground tab for interactive predictions.

    Returns
    -------
    pn.Column
        Panel layout with sliders, prediction output, and species images
    """
    # Sample images of Iris species (public domain / Wikimedia Commons)
    setosa_img = pn.Column(
        pn.pane.Markdown("**Iris Setosa**"),
        pn.pane.Image(
            "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a7/Irissetosa1.jpg/960px-Irissetosa1.jpg",
            height=200, sizing_mode="scale_both"
        )
    )
    versicolor_img = pn.Column(
        pn.pane.Markdown("**Iris Versicolor**"),
        pn.pane.Image(
            "https://upload.wikimedia.org/wikipedia/commons/4/41/Iris_versicolor_3.jpg",
            height=200, sizing_mode="scale_both"
        )
    )
    virginica_img = pn.Column(
        pn.pane.Markdown("**Iris Virginica**"),
        pn.pane.Image(
            "https://upload.wikimedia.org/wikipedia/commons/9/9f/Iris_virginica.jpg",
            height=200, sizing_mode="scale_both"
        )
    )

    return pn.Column(
        "### Playground: Try Your Own Values",
        "Adjust the sliders to set sepal/petal measurements and predict the Iris species.",
        sepal_length,
        sepal_width,
        petal_length,
        petal_width,
        predict_button,
        prediction_text,
        "#### Species Reference",
        pn.Row(setosa_img, versicolor_img, virginica_img)
    )



# ----------------------------------------------------------------------
# Dashboard Layout with Tabs
# ----------------------------------------------------------------------
eda_tab = create_eda_tab()
classification_tab = create_classification_tab()
playground_tab = create_playground_tab()

tabs = pn.Tabs(
    ("EDA", eda_tab),
    ("Classification", classification_tab),
    ("Playground", playground_tab)
)

tabs.servable() 