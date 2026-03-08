import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib
import os

def train_models():
    # Load Data
    data_path = 'models/synthetic_cancer_data.csv'
    if not os.path.exists(data_path):
        print("Data not found. Please run synthetic_data_generator.py first.")
        return

    df = pd.read_csv(data_path)
    
    # Encoders dict to save for inference
    encoders = {}
    
    # Encode Categorical Features
    categorical_cols = ['Gender', 'Alcohol_Frequency', 'Physical_Activity', 'Diet_Type', 'Stress_Level', 'Pollution_Exposure', 'Chemical_Exposure']
    
    for col in categorical_cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
        encoders[col] = le
    
    # Features and Target
    X = df.drop(columns=['Target_Cancer_Type', 'Risk_Level'])
    y_cancer = df['Target_Cancer_Type']
    y_risk = df['Risk_Level']
    
    # 1. Cancer Type Prediction Model
    print("Training Cancer Type Prediction Model...")
    X_train, X_test, y_train, y_test = train_test_split(X, y_cancer, test_size=0.2, random_state=42)
    rf_cancer = RandomForestClassifier(n_estimators=100, random_state=42)
    rf_cancer.fit(X_train, y_train)
    print(f"Cancer Model Accuracy: {rf_cancer.score(X_test, y_test) * 100:.2f}%")
    
    # 2. Risk Level Prediction Model
    print("Training Risk Level Prediction Model...")
    X_train_r, X_test_r, y_train_r, y_test_r = train_test_split(X, y_risk, test_size=0.2, random_state=42)
    rf_risk = RandomForestClassifier(n_estimators=100, random_state=42)
    rf_risk.fit(X_train_r, y_train_r)
    print(f"Risk Model Accuracy: {rf_risk.score(X_test_r, y_test_r) * 100:.2f}%")
    
    # Save Models and Encoders
    joblib.dump(rf_cancer, 'models/cancer_model.pkl')
    joblib.dump(rf_risk, 'models/risk_model.pkl')
    joblib.dump(encoders, 'models/encoders.pkl')
    
    print("Models and Encoders saved in 'models/' directory.")

if __name__ == "__main__":
    train_models()
