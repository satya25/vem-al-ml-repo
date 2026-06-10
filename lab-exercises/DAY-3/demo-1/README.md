# Demo 1: Supervised Learning - Linear Regression

## Overview
This demo visualizes the concept of **Supervised Learning** using a simple linear regression model. We map a single feature (e.g., house size) to a target value (e.g., price).

## Learning Objectives
1. Understand the mapping function: $f(x) = y$.
2. Visualize the "Line of Best Fit."
3. Observe how model parameters (weights) minimize the error between predictions and ground truth.

## How to Run
1. Activate your venv: `source ../../venv/Scripts/activate`
2. Run the dashboard: `panel serve main.py --show --port 8501`

That is a smart addition. For student-led training, ensuring they know how to version control their work is just as important as the code itself.

Here is the updated `README.md` content you can append to your `demo-1/README.md`.

---

### Git Workflow Instructions

To save your progress and push your code to your remote repository, follow these commands in your terminal:

1. **Initialize/Stage your files:**
```bash
git add .

``` 

2. **Commit your changes with a descriptive message:**
```bash
git commit -m "feat: implement house price regression dashboard with BS5 layout"

``` 

3. **Verify your remote connection (if not already linked):**
```bash
git remote -v

``` 

*(If no remote is listed, add it using: `git remote add origin <your-repository-url>`)*
4. **Push your local code to the remote repository:**
```bash
git push -u origin main

 