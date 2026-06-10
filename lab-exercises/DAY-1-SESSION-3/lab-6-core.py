#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Minimal TensorFlow demo using scikit-learn load_digits dataset
"""

import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
import tensorflow as tf

# 1. Load digits dataset (8x8 images → 64 features)
digits = load_digits()
X, y = digits.data, digits.target

# Normalize pixel values (0–16 → 0–1)
X = X / 16.0

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# One-hot encode labels
encoder = OneHotEncoder(sparse_output=False)
y_train_oh = encoder.fit_transform(y_train.reshape(-1, 1))
y_test_oh = encoder.transform(y_test.reshape(-1, 1))

# 2. Build TensorFlow model
model = tf.keras.models.Sequential([
    tf.keras.layers.Dense(64, activation="relu", input_shape=(64,)),
    tf.keras.layers.Dense(32, activation="relu"),
    tf.keras.layers.Dense(10, activation="softmax")
])

model.compile(optimizer="adam",
              loss="categorical_crossentropy",
              metrics=["accuracy"])

# 3. Train model
print("Training model...")
history = model.fit(
    X_train, y_train_oh,
    epochs=10,
    batch_size=32,
    validation_split=0.1,
    verbose=2
)

# 4. Evaluate model
loss, acc = model.evaluate(X_test, y_test_oh, verbose=0)
print(f"\n✅ Test accuracy: {acc:.4f}")
