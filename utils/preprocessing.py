import joblib
import pandas as pd
import os

# Load encoders
MODEL_PATH = 'models/encoders.pkl'
encoders = None

if os.path.exists(MODEL_PATH):
    encoders = joblib.load(MODEL_PATH)

def preprocess_input(form_data):
    """
    Transforms raw form data into the format expected by the model.
    """
    if not encoders:
        raise Exception("Encoders not found. Model training required.")

    # Map form fields to model columns
    # Expected keys matches HTML form names
    data = {
        'Age': int(form_data['age']),
        'Gender': form_data['gender'],
        'Smoking_Years': int(form_data['smoking_years']),
        'Alcohol_Frequency': form_data['alcohol_freq'],
        'Physical_Activity': form_data['activity'],
        'Diet_Type': form_data['diet'],
        'Stress_Level': form_data['stress'],
        'Sleep_Hours': int(form_data['sleep']),
        'Pollution_Exposure': form_data['pollution'],
        'Chemical_Exposure': form_data['chemical']
    }
    
    df = pd.DataFrame([data])
    
    # Encode categorical variables
    categorical_cols = ['Gender', 'Alcohol_Frequency', 'Physical_Activity', 'Diet_Type', 'Stress_Level', 'Pollution_Exposure', 'Chemical_Exposure']
    
    for col in categorical_cols:
        le = encoders.get(col)
        # Handle unseen labels loosely or strictly? 
        # For simplicity, we assume the form restrictions match the training data options.
        try:
             df[col] = le.transform(df[col])
        except ValueError:
             # Fallback for unexpected values not in training set (e.g. if we add a new option)
             # Default to 0 or mode
             df[col] = 0 
             
    return df
