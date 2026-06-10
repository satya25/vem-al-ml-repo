
## AI ALCHEMYHUB - Hands-on Machine Learning Lab

---

## 📌 Project Overview

This project is a **beginner-friendly Natural Language Processing (NLP) application** that classifies emails as:

- 📩 Normal Email (Ham)
- 🚫 Spam Email

It demonstrates a complete ML pipeline:
- Data loading
- Text preprocessing
- Feature extraction (Bag of Words)
- Model training (Naive Bayes)
- Real-time prediction using Streamlit

---

## 🎯 Learning Objectives

By completing this project, students will learn:

- How to process text data for Machine Learning
- How Bag-of-Words (CountVectorizer) works
- How Naive Bayes is used for text classification
- How to build a simple interactive ML web app using Streamlit

---

## 📁 Project Structure

```

spam-email-detector/
│
├── app.py                  # Streamlit application
├── requirements.txt       # Dependencies
├── LICENSE
├── README.md
│
├── data/
│   └── spam_emails.csv    # Dataset
│
├── utils/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── model.py
│   └── __init__.py
│
└── assets/

````

---

## ⚙️ Installation

### Step 1: Navigate to project folder
```bash
cd projects/spam-email-detector
````

### Step 2: Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 How to Run the App

### IMPORTANT: Run on PORT 7040 ONLY

```bash
streamlit run app.py --server.port 7040
```

---

## 🌐 Open in Browser

```
http://localhost:7040
```

---

## 🧠 How It Works

1. Load dataset (`spam_emails.csv`)
2. Clean text (lowercase + basic preprocessing)
3. Convert text → numbers using **CountVectorizer**
4. Train **Naive Bayes classifier**
5. User enters email text
6. Model predicts:

   * Spam 🚫
   * Not Spam 📩

---

## 🧪 Example Input

```
Congratulations! You won a free lottery. Click here now!!!
```

### Output:

```
🚫 Spam
```

---

## ⚠️ Notes for Students

* Do NOT modify dataset structure
* Do NOT rename columns
* Keep project structure unchanged
* Focus on understanding ML flow, not complexity

---

## 🎓 Skills Covered

* NLP Basics
* Text Classification
* Feature Extraction
* Streamlit UI
* End-to-End ML Pipeline

---

## 📌 Author

AI ALCHEMYHUB
Industry-Ready AI Training Program
© 2026 All Rights Reserved


