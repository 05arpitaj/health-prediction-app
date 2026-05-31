# Health Prediction Application

## Project Overview

This project is a Health Prediction Application developed using Python Flask and Machine Learning.

The application allows users to:
- Add patient health records
- Predict possible disease risks
- Store patient data in database
- Update records
- Delete records
- View all patient records

Machine Learning is used to predict possible health conditions based on:
- Glucose
- Haemoglobin
- Cholesterol

---

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- Bootstrap
- Scikit-learn
- SQLAlchemy

---

## Features

- CRUD Operations
- Health Risk Prediction
- Machine Learning Integration
- Database Storage
- User-Friendly Interface
- Input Validation

---

## Machine Learning Model

A Decision Tree Classifier model was trained using Scikit-learn.

The trained model predicts:
- Diabetes Risk
- Heart Risk
- Anemia Risk
- Healthy Condition

---

## How to Run the Project

1. Install required libraries

pip install flask flask-sqlalchemy pandas scikit-learn joblib

2. Run ML model training

python train_model.py

3. Run Flask application

python app.py

4. Open browser

http://127.0.0.1:5000

---

## Author

Arpita Jadhav