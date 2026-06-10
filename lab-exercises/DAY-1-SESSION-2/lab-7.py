"""
AI ALCHEMYHUB: Module 1.2
Lab Script: Tabbed Dashboard
Focus: Utilizing pn.Tabs to organize visualizations into a tabbed layout.
Author: AI ALCHEMYHUB Instructor
Standards: PEP 8 Compliant
"""

import panel as pn
import matplotlib.pyplot as plt
import numpy as np

# Initialize the Panel extension
pn.extension()

def create_tabbed_dashboard():
    # --- 1. DATA INITIALIZATION ---
    time_domain = np.linspace(0, 10, 100)
    series_alpha = np.sin(time_domain)
    series_beta = np.cos(time_domain)
    series_gamma = np.sin(time_domain) * np.cos(time_domain)

    # --- 2. PLOT GENERATION ---
    def generate_line_chart(data, color, title):
        fig = plt.figure(figsize=(8, 5))
        plt.plot(time_domain, data, color=color, linewidth=2)
        plt.title(title, fontsize=14)
        plt.xlabel("Time (s)")
        plt.ylabel("Amplitude")
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.tight_layout()
        return fig

    # --- 3. PANEL TABS CONSTRUCTION ---
    chart_a = pn.pane.Matplotlib(generate_line_chart(series_alpha, 'blue', 'Sine Trend'), tight=True)
    chart_b = pn.pane.Matplotlib(generate_line_chart(series_beta, 'red', 'Cosine Trend'), tight=True)
    chart_c = pn.pane.Matplotlib(generate_line_chart(series_gamma, 'purple', 'Modulated Trend'), tight=True)

    # Use pn.Tabs instead of pn.Row to create distinct tabbed sections
    tabs = pn.Tabs(
        ("Sine Trend", chart_a),
        ("Cosine Trend", chart_b),
        ("Modulated Trend", chart_c)
    )

    return pn.Column("# Dashboard: Tabbed Trend Analysis", tabs)

# Instantiate and mark as servable
dashboard = create_tabbed_dashboard()
dashboard.servable()