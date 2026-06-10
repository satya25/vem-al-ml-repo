"""
Project: Supervised Learning Visualization
File: main.py

Description: 
This interactive dashboard serves as a foundational educational tool designed 
to demystify the core mechanics of supervised machine learning. By leveraging 
the Panel framework, the application transforms static linear regression into 
an engaging, interactive experience. It visualizes a synthetic dataset and 
fits a Linear Regression model to determine a trend line.

Users can manipulate a 'FloatSlider' widget to manually adjust the model's 
intercept. This direct interaction provides a real-time visual representation 
of how the model's 'hypothesis' shifts relative to the data, mirroring the 
iterative weight-adjustment processes—such as Gradient Descent—that algorithms 
normally perform autonomously. The dual-pane interface allows for immediate 
pedagogical feedback, clearly illustrating how minimizing vertical distance 
(residuals) between data points and the trend line is the primary objective 
in supervised learning.

Usage: 
1. Ensure the required libraries are installed: panel, numpy, matplotlib, scikit-learn.
2. Open your terminal in the directory containing this file.
3. Execute the command: 'panel serve main.py --show'
4. The dashboard will automatically launch in your default web browser.
"""


import panel as pn
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Initialize Panel with Bootstrap template
pn.extension(design='bootstrap')

# Generate synthetic data
np.random.seed(42)
X = 2 * np.random.rand(50, 1)
y = 4 + 3 * X + np.random.randn(50, 1)

def get_dashboard_content(intercept_offset):
    model = LinearRegression()
    model.fit(X, y)
    model.intercept_ += intercept_offset
    
    # 1. Graph Generation
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.scatter(X, y, color='blue', alpha=0.6, label='Actual Data')
    ax.plot(X, model.predict(X), color='red', linewidth=2, label='Trend Line')
    ax.set_title("Supervised Learning: Trend Discovery")
    ax.legend()
    
    # 2. Dynamic Interpretation
    explanation = f"""
    ### Interpretation
    **Current Intercept Offset:** {intercept_offset:.1f}
    
    The red line represents the 'Hypothesis' the model has learned. 
    In supervised learning, the goal is to adjust this line so the 
    vertical distance (error) between the blue dots and the line 
    is minimized. 
    
    By moving this slider, you are manually performing the 
    'Optimization' process that a machine normally does 
    automatically via Gradient Descent.
    """
    return fig, explanation

# Layout Components
slider = pn.widgets.FloatSlider(name='Adjust Intercept', start=-2, end=2, step=0.1, value=0)
graph_pane = pn.pane.Matplotlib(sizing_mode='stretch_width')
text_pane = pn.pane.Markdown(sizing_mode='stretch_width')

def update(event):
    fig, txt = get_dashboard_content(slider.value)
    graph_pane.object = fig
    text_pane.object = txt

slider.param.watch(update, 'value')
update(None) # Initial call

# BS5 Layout: Row with two Columns (col-6 each)
layout = pn.Row(
    pn.Column(graph_pane, sizing_mode='stretch_width', css_classes=['col-6']),
    pn.Column(text_pane, sizing_mode='stretch_width', css_classes=['col-6']),
    sizing_mode='stretch_width'
)

pn.template.BootstrapTemplate(
    title="Demo 1: Supervised Learning",
    main=[slider, layout]
).servable()