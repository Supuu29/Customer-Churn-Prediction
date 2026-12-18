
# Intelligent Customer Churn Prediction & Retention System

## Project Overview

The Intelligent Customer Churn Prediction & Retention System is an end-to-end Machine Learning project that predicts whether a telecom customer is likely to leave a service.

The system analyzes customer information, predicts churn probability, identifies customer risk levels, and provides personalized retention recommendations.

## Project Objectives

- Predict customer churn using Machine Learning.
- Identify customers with Low, Medium, and High churn risk.
- Analyze customer behavior and churn patterns.
- Segment customers using K-Means Clustering.
- Provide actionable customer retention recommendations.

## Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- TensorFlow
- SQLite
- Flask
- HTML, CSS, JavaScript
- Git and GitHub

## Machine Learning Models

1. Logistic Regression
2. Decision Tree
3. Random Forest
4. Artificial Neural Network (ANN)
5. K-Means Clustering

## Model Performance

| Model | Accuracy | Precision | Recall | F1-Score |
|---|---:|---:|---:|---:|
| Logistic Regression | 80.55% | 65.72% | 55.88% | 60.40% |
| Decision Tree | 79.84% | 63.47% | 56.68% | 59.89% |
| Random Forest | 77.79% | 60.34% | 47.59% | 53.21% |
| ANN | 79.56% | 62.65% | 56.95% | 59.66% |

Logistic Regression was selected for the prediction application based on its overall evaluation results.

## Key Features

- Customer churn prediction.
- Churn probability calculation.
- Customer risk classification.
- Personalized retention recommendations.
- Interactive web dashboard.
- Flask-based prediction API.
- Customer segmentation using K-Means.
- SQL-based customer analysis.
## Project Dashboard

![Customer Churn Prediction Dashboard](screenshots/dashboard.png)

## Risk Classification

| Risk Level | Churn Probability | Recommendation |
|---|---|---|
| Low | Below 30% | Maintain service quality and customer satisfaction |
| Medium | 30%–60% | Provide customer support and engagement offers |
| High | Above 60% | Offer discounts and personalized retention offers |

## Project Structure

```text
Customer-Churn-Prediction/
│
├── data/
├── database/
├── models/
├── notebooks/
├── reports/
├── src/
├── static/
├── templates/
├── app.py
├── requirements.txt
├── Procfile
├── .gitignore
└── README.md
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd Customer-Churn-Prediction
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open the dashboard

```text
http://127.0.0.1:5000/
```

## Dataset

IBM Telco Customer Churn dataset containing 7,043 customer records and 21 columns.

## Future Improvements

- Deploy the application online.
- Improve model performance through hyperparameter tuning.
- Add interactive analytics and visualizations.
- Enhance customer retention strategies.

## Author

Supriya Ashok Mahajan

B.Tech – Artificial Intelligence
