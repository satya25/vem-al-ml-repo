"""
AI ALCHEMYHUB: Module 1.3
Lab-5: Unsupervised Learning - Clustering & Dimensionality Reduction
Focus: Allowing the AI to discover inherent patterns (clusters) in data
       without explicit labels.

Author: AI ALCHEMYHUB Instructor
Standards: PEP 8 Compliant, Verbose Documentation

Usage:

    $ panel serve lab-5.py --show --port 8570
    
"""

import panel as pn
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_wine
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

# Initialize Panel extension to enable browser-based dashboard interactivity.
pn.extension()

def get_processed_data():
    """
    Loads raw Wine data and performs standard scaling. Clustering algorithms 
    calculate the 'distance' between points; if one feature (like Alcohol) is 
    measured in 0-15 and another (like Magnesium) in 0-200, the larger 
    feature will dominate. Scaling ensures all features have equal weight.
    """
    wine = load_wine()
    df = pd.DataFrame(wine.data, columns=wine.feature_names)
    
    # Scale data for the clustering algorithm
    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(wine.data)
    
    return df, scaled_data

def perform_clustering(n_clusters, data):
    """
    Applies the K-Means algorithm to group data points and uses PCA 
    (Principal Component Analysis) to reduce 13 chemical features into 
    two axes for visual representation.
    """
    # K-Means partitions the data into 'k' clusters based on distance.
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    labels = kmeans.fit_predict(data)
    
    # PCA project high-dimensional data into a 2D plane while 
    # preserving as much variance (pattern) as possible.
    pca = PCA(n_components=2)
    components = pca.fit_transform(data)
    
    return components, labels

# Load data once for the UI
raw_df, scaled_data = get_processed_data()

# --- PANEL UI COMPONENTS ---
n_clusters = pn.widgets.IntSlider(name='Number of Clusters (K)', start=2, end=6, step=1, value=3)

@pn.depends(n_clusters)
def render_cluster_map(k):
    """
    Generates a scatter plot representing how the AI groups the wines.
    """
    coords, labels = perform_clustering(k, scaled_data)
    df_plot = pd.DataFrame(coords, columns=['PCA1', 'PCA2'])
    df_plot['Cluster'] = labels
    
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.scatterplot(
        data=df_plot, x='PCA1', y='PCA2', hue='Cluster', 
        palette='viridis', s=100, ax=ax
    )
    ax.set_title(f"AI Discovery: Natural Patterns in Wine Chemistry")
    
    plt.tight_layout()
    return pn.pane.Matplotlib(fig, sizing_mode='scale_width')

# Construct the layout with a Data Explorer tab for grounding and an ML tab for discovery.
tabs = pn.Tabs(
    ("📊 Data Explorer", pn.Column(
        "### Raw Chemical Profiles", 
        raw_df.head(15), 
        sizing_mode='stretch_width'
    )),
    ("🤖 Unsupervised Pattern Discovery", pn.Column(
        "### AI-Driven Clustering",
        "Watch as the AI groups wines based on chemical signatures without using predefined labels.",
        n_clusters,
        render_cluster_map,
        sizing_mode='stretch_width'
    ))
)

dashboard = pn.Column("# 🌐 Clustering & Dimensionality Reduction", tabs, sizing_mode='stretch_width')
dashboard.servable()