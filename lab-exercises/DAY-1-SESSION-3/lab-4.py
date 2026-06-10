"""
AI ALCHEMYHUB: Module 1.3
Lab-4: Wine Classification & Model Auditing
Focus: This application provides an interactive audit of a Random Forest 
       classifier. It demonstrates how to visualize model decision-making 
       via Feature Importance and evaluate classification performance via 
       a Confusion Matrix.

Author: AI ALCHEMYHUB Instructor
Standards: PEP 8 Compliant, Verbose Documentation

Usage:

 $ panel serve lab-4.py --show --port 8560
"""

import panel as pn
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix
 
# Initialize the Panel extension to enable the rendering of interactive 
# components, layouts, and data applications in the browser.
pn.extension()

def get_wine_data():
    """
    Loads the Wine dataset from Scikit-Learn, structures it into a 
    Pandas DataFrame, and labels the target species for clarity.

    Returns:
        tuple: A Pandas DataFrame containing feature data and wine types,
               and a list of target names (class labels).
    """
    wine = load_wine()
    df = pd.DataFrame(wine.data, columns=wine.feature_names)
    df['Wine_Type'] = [wine.target_names[i] for i in wine.target]
    return df, wine.target_names

def run_ml_pipeline(n_estimators):
    """
    Executes the Machine Learning lifecycle: Data splitting, model 
    instantiation, training on the training set, and returning the 
    trained model and test data for evaluation.

    Args:
        n_estimators (int): The number of decision trees in the forest.

    Returns:
        tuple: The trained RandomForest model, training features, 
               training targets, test features, and test targets.
    """
    df, _ = get_wine_data()
    X = df.drop(columns=['Wine_Type'])
    y = df['Wine_Type']
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42
    )
    
    model = RandomForestClassifier(n_estimators=n_estimators, random_state=42)
    model.fit(X_train, y_train)
    return model, X, y, X_test, y_test

# The slider widget allows users to dynamically control the model's 
# complexity (n_estimators) without needing to re-run the script manually.
n_trees = pn.widgets.IntSlider(
    name='Number of Decision Trees', start=10, end=200, step=10, value=50
)

@pn.depends(n_trees)
def render_dashboard(n_estimators):
    """
    Generates a responsive visual dashboard containing the 'Feature 
    Importance' and 'Confusion Matrix' plots.
    """
    model, X, y, X_test, y_test = run_ml_pipeline(n_estimators)
    preds = model.predict(X_test)
    
    # We constrain figure size to ensure it fits within typical browser 
    # viewports, preventing horizontal scrollbars.
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    
    # FEATURE IMPORTANCE: This metric measures how much each feature 
    # contributes to the model's ability to classify the wines. A higher 
    # score means the feature is a 'strong driver' of the decision.
    importances = pd.Series(
        model.feature_importances_, index=X.columns
    ).sort_values(ascending=False)
    
    #sns.barplot(x=importances.values, y=importances.index, ax=ax1, palette='magma')
    sns.barplot(x=importances.values, y=importances.index, ax=ax1, palette='magma', hue=importances.index, legend=False)
    ax1.set_title("Feature Importance (Model Drivers)")
    
    # CONFUSION MATRIX: This is an audit tool that maps true categories 
    # against predicted categories. It shows precisely where the model is 
    # accurate and which wine types it tends to confuse with one another.
    cm = confusion_matrix(y_test, preds)
    sns.heatmap(cm, annot=True, fmt='d', ax=ax2, cmap='Blues', cbar=False)
    ax2.set_title("Audit: Confusion Matrix")
    
    plt.tight_layout()
    # Using sizing_mode='scale_width' ensures the Matplotlib figure 
    # scales its resolution relative to the browser window size.
    return pn.pane.Matplotlib(fig, sizing_mode='scale_width')

# Construct the UI using responsive tabs to organize the 'Data' and 'Audit' views.
tabs = pn.Tabs(
    ("📊 Data Explorer", pn.Column(
        get_wine_data()[0].head(15), 
        sizing_mode='stretch_width'
    )),
    ("🤖 ML Audit Dashboard", pn.Column(
        "### Random Forest Model Visualization",
        n_trees,
        render_dashboard,
        sizing_mode='stretch_width'
    ))
)

# Assemble the final application container with global responsive settings.
dashboard = pn.Column(
    "# 🍷 Advanced Wine Intelligence Dashboard", 
    tabs, 
    sizing_mode='stretch_width'
)

# Make the dashboard servable by the Panel server.
dashboard.servable()