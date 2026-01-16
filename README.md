# AI-Based Phishing Email Detection

This project implements a machine learning model to detect phishing and spam emails using natural language processing techniques.

# Features
- Email text preprocessing
- TF-IDF vectorization
- Logistic Regression classifier
- Model persistence using joblib

# Tech Stack
- Python
- Pandas
- Scikit-learn
- NLP (TF-IDF)

# Project Structure


cyber_project/
│── train.py
│── app.py
│── requirements.txt
│── .gitignore

# How to Run
1. Clone the repository
2. Install dependencies
   pip install -r requirements.txt
3. Train the model
   python train.py

# Dataset
Due to GitHub file size limitations, the dataset is not included in this repository.

You can download a similar phishing email dataset from:
- Kaggle (https://www.kaggle.com/datasets/naserabdullahalam/phishing-email-dataset)

# Future Improvements
- Deep learning-based classification
- Real-time phishing detection API
- Email header analysis
