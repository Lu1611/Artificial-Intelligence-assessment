import pandas as pd

def heuristic_diabetes_risk_model(patient_data: dict) -> tuple:
    """
    Simulates a clinician's reasoning using an ordered set of IF-THEN-ELSE rules.
    Checks for immediate high-risk factors first.
    
    Args:
        patient_data: A dictionary containing patient risk factors.
                      e.g., {'Fasting_Glucose': 110, 'BMI': 32, 'Age': 50, 
                             'Family_History': 1, 'BP_Systolic': 130, 'LDL': 150}
                             
    Returns:
        A tuple (Risk_Prediction, Action_Recommendation)
    """
    
    # --- Rule 1: Immediate High Risk (Diabetes) ---
    if patient_data['Fasting_Glucose'] > 126:
        return "High Risk", "Recommend Immediate Diagnostic Screening (Likely Diabetes)"

    # --- Rule 2: Multiple Major Risk Factors Accumulation ---
    risk_score = 0
    
    if patient_data['BMI'] >= 30:
        risk_score += 2  # Obese
    elif patient_data['BMI'] >= 25:
        risk_score += 1  # Overweight

    if patient_data['Age'] >= 45:
        risk_score += 1  # Age Trigger

    if patient_data['Family_History'] == 1:
        risk_score += 1  # Strong Genetic Factor
    
    if patient_data['Fasting_Glucose'] >= 100:
        risk_score += 2 # Pre-diabetic range

    if risk_score >= 4:
        return "High Risk", "Recommend Comprehensive Screening & Lifestyle Intervention"

    # --- Rule 3: Medium Risk (Cardio-Metabolic Comorbidity) ---
    is_hypertensive = patient_data['BP_Systolic'] >= 140 or patient_data['BP_Diastolic'] >= 90
    is_high_ldl = patient_data['LDL'] >= 160
    
    if (is_hypertensive and is_high_ldl) or (patient_data['Fasting_Glucose'] >= 100):
        return "Medium Risk", "Recommend Lipid/BP Management & Lifestyle Modifications"
        
    # --- Rule 4: Low Risk (Routine Care) ---
    return "Low Risk", "Routine Annual Check-up and Health Maintenance"

# Example Usage:
patient_A = {'Fasting_Glucose': 130, 'BMI': 28, 'Age': 40, 
             'Family_History': 0, 'BP_Systolic': 120, 'BP_Diastolic': 80, 'LDL': 140}
patient_B = {'Fasting_Glucose': 95, 'BMI': 32, 'Age': 55, 
             'Family_History': 1, 'BP_Systolic': 110, 'BP_Diastolic': 70, 'LDL': 150}

print(f"Patient A Result: {heuristic_diabetes_risk_model(patient_A)}")
print(f"Patient B Result: {heuristic_diabetes_risk_model(patient_B)}")