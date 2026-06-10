"""
Project: Classification Audit & Confusion Matrix Visualization
File: main.py

Description:
This application provides an interactive audit dashboard for classification 
models, focusing on the critical trade-offs represented by the Confusion Matrix. 
In real-world machine learning, raw accuracy is often an insufficient metric; 
this tool demonstrates how adjusting a classification threshold shifts the 
balance between Type I (False Positives) and Type II (False Negatives) errors.

Usage:
1. Ensure the required libraries are installed: panel, seaborn, matplotlib, numpy.
2. Open your terminal in the directory containing this file.
3. Execute the command: 'panel serve main.py --show'
"""

import panel as pn
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import textwrap

# Initialize Panel with Bootstrap template
pn.extension(design='bootstrap')

def get_audit_view(threshold):
    # Simulated Confusion Matrix: [[TN, FP], [FN, TP]]
    cm = np.array([[85, 15 - threshold], [threshold, 80]])
    
    # 1. Graph Generation
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=ax,
                xticklabels=['Predict Negative', 'Predict Positive'],
                yticklabels=['Actual Negative', 'Actual Positive'])
    ax.set_title("Classification Audit: Confusion Matrix")
    
    # 2. Dynamic Interpretation using textwrap.dedent
    # This allows for massive strings without indentation errors
    explanation = textwrap.dedent(f"""
        ### Interpretation
        **Audit Sensitivity Tuning:** {threshold}

        In real-world classification, 'Accuracy' is often misleading. This matrix 
        reveals the model's **Blind Spots**.

        ---
        ### 📖 Glossary of Terms
        * **Confusion Matrix:** A table layout that maps model predictions 
          against actual ground truth.
        * **Threshold:** The probability limit used to decide a classification 
          label (e.g., if > 0.5, then 'Positive').
        * **False Positives (FP):** "Type I Error" – The model predicted 
          Positive, but it was actually Negative (e.g., False Alarm).
        * **False Negatives (FN):** "Type II Error" – The model predicted 
          Negative, but it was actually Positive (e.g., Missed Detection).
        * **Precision:** Accuracy of positive predictions (Are we trustworthy?).
        * **Recall:** Ability to find all positive instances (Did we miss anyone?).
        ---

        By moving the slider, you see how changing the **Threshold** forces 
        a trade-off between FP and FN. This is why professional auditors 
        use Precision and Recall to balance these risks rather than 
        relying on raw accuracy.
        """)
    return fig, explanation

# Layout Components
slider = pn.widgets.IntSlider(name='Adjust Sensitivity Threshold', start=0, end=15, value=5)
graph_pane = pn.pane.Matplotlib(sizing_mode='stretch_width')
text_pane = pn.pane.Markdown(sizing_mode='stretch_width')

def update(event):
    fig, txt = get_audit_view(slider.value)
    graph_pane.object = fig
    text_pane.object = txt

slider.param.watch(update, 'value')
update(None) # Initial call

# BS5 Layout: Row with two Columns (col-6 each)
layout = pn.Row(
    pn.Column(graph_pane, css_classes=['col-6']),
    pn.Column(text_pane, css_classes=['col-6'])
)

pn.template.BootstrapTemplate(
    title="Demo 4: Classification Audit", 
    main=[slider, layout]
).servable()