# 🎓 Student Performance Prediction

An end-to-end Machine Learning project that predicts student exam scores using academic performance, lifestyle, and socio-economic factors.

The project follows a modular production-style architecture with preprocessing, model training, evaluation, comparison, prediction, and an interactive Streamlit web application.

---

## 🚀 Project Overview

This project predicts a student's final exam score using multiple features such as:

- Hours Studied
- Attendance
- Previous Scores
- Teacher Quality
- Motivation Level
- Family Income
- Internet Access
- School Type
- Physical Activity
- and more...

The best performing model is deployed using **Streamlit**.

---

## 📊 Dataset

- Source: Kaggle
- Dataset: Student Performance Factors

Target Variable:

```
Exam_Score
```

Total Features:

```
19 Input Features
```

---

## 🧠 Machine Learning Workflow

```
Dataset
      │
      ▼
Data Cleaning
      │
      ▼
Missing Value Handling
      │
      ▼
Categorical Encoding
      │
      ▼
Train-Test Split
      │
      ▼
Model Training
      │
      ▼
Model Evaluation
      │
      ▼
Model Comparison
      │
      ▼
Best Model Selection
      │
      ▼
Model Saving
      │
      ▼
Streamlit Deployment
```

---

## 🤖 Models Used

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Gradient Boosting Regressor

---

## 📈 Model Performance

| Model | R² Score |
|--------|---------:|
| Linear Regression | **0.7709** |
| Gradient Boosting | 0.7343 |
| Random Forest | 0.6661 |
| Decision Tree | 0.3456 |

🏆 **Best Model:** Linear Regression

---

## 🛠 Tech Stack

### Programming Language

- Python

### Libraries

- Pandas
- NumPy
- Scikit-learn
- Joblib
- Streamlit

---

## 📂 Project Structure

```text
Student-Performance-Prediction/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   └── StudentPerformanceFactors.csv
│
├── models/
│   └── linear_regression_model.pkl
│
├── notebooks/
│   └── student_score_prediction.ipynb
│
├── images/
│   └── app_screenshot.png
│
└── src/
    ├── config.py
    ├── preprocess.py
    ├── train.py
    ├── predict.py
    ├── evaluate.py
    ├── compare_models.py
    ├── utils.py
    └── __init__.py
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/Jatinsinh2006/Student-Performance-Prediction.git
```

Go to project folder

```bash
cd Student-Performance-Prediction
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## 📸 Application

Add your application screenshot here.

Example:

```
images/app_screenshot.png
```

---

## 🎯 Features

- End-to-End Machine Learning Pipeline
- Missing Value Handling
- Categorical Feature Encoding
- Multiple Model Comparison
- Automatic Best Model Selection
- Model Saving using Joblib
- Interactive Streamlit Dashboard
- Clean Modular Code Structure

---

## 🚀 Future Improvements

- Hyperparameter Tuning
- Cross Validation
- Feature Importance Visualization
- Model Explainability (SHAP)
- Cloud Deployment
- Docker Support

---

## 👨‍💻 Developer

**Jatinsinh Solanki**

Aspiring Data Scientist

GitHub: Jatinsinh2006

LinkedIn: Jatinsinh Solanki

---

⭐ If you like this project, consider giving it a Star.
