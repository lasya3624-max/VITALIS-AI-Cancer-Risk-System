import pandas as pd
import numpy as np
import random

def generate_user_data(n_samples=5000):
    data = []
    cancer_types = ['Lung Cancer', 'Oral Cancer', 'Liver Cancer', 'Colorectal Cancer', 'Breast/Cervical Cancer']
    
    for _ in range(n_samples):
        # Basic Profile
        age = random.randint(18, 80)
        gender = random.choice(['Male', 'Female'])
        
        # Lifestyle Factors
        smoking_years = random.choices([0, random.randint(1, 40)], weights=[0.6, 0.4])[0] if age > 18 else 0
        alcohol_freq = random.choice(['Never', 'Occasional', 'Frequent', 'Daily'])
        physical_activity = random.choice(['Sedentary', 'Moderate', 'Active'])
        diet = random.choice(['Healthy', 'Mixed', 'Unhealthy'])
        stress = random.choice(['Low', 'Medium', 'High'])
        sleep_hours = random.randint(4, 10)
        
        # Environmental Exposure
        pollution_exposure = random.choice(['Low', 'Medium', 'High'])
        chemical_exposure = random.choice(['No', 'Yes'])
        
        # Determine Risk Probability based on Logic (Weighted Scoring)
        risk_score = 0
        target_cancer = []
        
        # Logic: Lung Cancer
        if smoking_years > 10 or pollution_exposure == 'High':
            risk_score += 0.3
            if smoking_years > 20: risk_score += 0.4
            if random.random() < risk_score: target_cancer.append('Lung Cancer')

        # Logic: Oral Cancer
        if smoking_years > 5 and alcohol_freq in ['Frequent', 'Daily']:
            target_cancer.append('Oral Cancer') if random.random() < 0.6 else None
            
        # Logic: Liver Cancer
        if alcohol_freq == 'Daily' or (alcohol_freq == 'Frequent' and diet == 'Unhealthy'):
            target_cancer.append('Liver Cancer') if random.random() < 0.5 else None
            
        # Logic: Colorectal Cancer
        if diet == 'Unhealthy' and physical_activity == 'Sedentary':
            target_cancer.append('Colorectal Cancer') if random.random() < 0.4 else None
            
        # Logic: Breast/Cervical (Females only)
        if gender == 'Female' and (age > 40 or stress == 'High'):
             target_cancer.append('Breast/Cervical Cancer') if random.random() < 0.3 else None

        # Logic: Low Risk / No Cancer (Control Group)
        if not target_cancer:
            target_cancer.append('No High Risk')

        # Create a row for each target found (Multi-label simplified to multi-row or single dominant)
        # For simplicity in this exam project, we'll pick the most prominent one or "No High Risk"
        primary_risk = target_cancer[0]
        
        # Categorize Risk Level
        risk_level = 'Low'
        if primary_risk != 'No High Risk':
            # Randomized variation for realism
            lev = random.random()
            if lev > 0.7: risk_level = 'High'
            elif lev > 0.3: risk_level = 'Medium'
            else: risk_level = 'Low'
        else:
            risk_level = 'Low'

        data.append({
            'Age': age,
            'Gender': gender,
            'Smoking_Years': smoking_years,
            'Alcohol_Frequency': alcohol_freq,
            'Physical_Activity': physical_activity,
            'Diet_Type': diet,
            'Stress_Level': stress,
            'Sleep_Hours': sleep_hours,
            'Pollution_Exposure': pollution_exposure,
            'Chemical_Exposure': chemical_exposure,
            'Target_Cancer_Type': primary_risk,
            'Risk_Level': risk_level
        })
        
    df = pd.DataFrame(data)
    return df

if __name__ == "__main__":
    print("Generating synthetic data...")
    df = generate_user_data(5000)
    df.to_csv('models/synthetic_cancer_data.csv', index=False)
    print("Data generated and saved to models/synthetic_cancer_data.csv")
