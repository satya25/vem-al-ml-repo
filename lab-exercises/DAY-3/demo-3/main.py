"""
Project: Reinforcement Learning (RL) Reward Visualization
File: main.py

Description:
This application serves as an educational bridge to understanding Reinforcement 
Learning (RL), a paradigm where an autonomous 'Agent' learns to make decisions 
through trial and error within a dynamic 'Environment'. Unlike supervised or 
unsupervised learning, RL is driven by a reward signal that provides feedback 
on the effectiveness of the agent's actions over time.

The dashboard features a simulation that models an agent's progress toward an 
optimal policy. By manipulating the 'Training Iterations' slider, users can 
visualize the mathematical growth of the reward signal, typically represented 
by an exponential curve that levels off as the agent converges toward 
maximum proficiency. 

Included in the layout is a conceptual visualization of the RL feedback loop, 
which highlights the constant interplay between the agent, its actions, and 
the environment’s state transitions. This interactive model helps clarify 
how agents refine their strategies to maximize long-term cumulative rewards, 
making it an excellent tool for understanding the underlying mechanics of 
modern AI breakthroughs, such as robotic control, game-playing algorithms, 
and automated resource management.

Usage:
1. Ensure the required libraries are installed: panel, matplotlib, numpy.
2. Ensure 'licensed-image.jpg' is located in the same directory as this script.
3. Open your terminal in the directory containing this file.
4. Execute the command: 'panel serve main.py --show'
5. The interactive reinforcement learning dashboard will launch in your browser.
"""

import panel as pn
import matplotlib.pyplot as plt
import numpy as np

# Initialize Panel with Bootstrap template
pn.extension(design='bootstrap')

def get_rl_view(iterations):
    # Simulated reward curve for an agent learning to balance
    x = np.arange(iterations)
    y = 1 - np.exp(-x / 10) 
    
    # 1. Graph Generation
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(x, y, color='green', linewidth=3)
    ax.set_ylim(0, 1.1)
    ax.set_title("Reinforcement Learning: Reward Growth")
    
    # 2. Text Content
    explanation = f"""
    ### Interpretation
    **Training Iteration:** {iterations}
    
    In Reinforcement Learning, an 'Agent' interacts with an 'Environment'. 
    The agent receives a **Reward Signal** based on its actions.
    
    The curve shows the agent learning over time: it starts with low 
    rewards and gradually optimizes its strategy. The diagram on the 
    right illustrates the core feedback loop of this paradigm.
    """
    return fig, explanation

# Layout Components
slider = pn.widgets.IntSlider(name='Training Iterations', start=1, end=50, value=25)
graph_pane = pn.pane.Matplotlib(sizing_mode='stretch_width')
text_pane = pn.pane.Markdown(sizing_mode='stretch_width')

# Add Image Pane for the reinforcement learning loop
image_pane = pn.pane.Image('licensed-image.jpg', width=400, sizing_mode='fixed')

def update(event):
    fig, txt = get_rl_view(slider.value)
    graph_pane.object = fig
    text_pane.object = txt

slider.param.watch(update, 'value')
update(None)

# BS5 Layout: Row with two Columns (col-6 each)
layout = pn.Row(
    pn.Column(graph_pane, css_classes=['col-6']),
    pn.Column(text_pane, image_pane, css_classes=['col-6'])
)

pn.template.BootstrapTemplate(
    title="Demo 3: Reinforcement Learning", 
    main=[slider, layout]
).servable()