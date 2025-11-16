import pandas as pd
import numpy as np

# --- 1. Heuristic Rule-Based System (Expert System) ---

def heuristic_diabetes_risk_model(patient_data):
    """
    Predicts diabetes risk based on a set of prioritized clinical expert rules.
    This model uses severity/urgency checks first, then a point-based system.
    """
    
    # Priority Rule 1: Immediate Medical Alert (Clear Diabetic Levels)
    # Fasting Glucose >= 126 mg/dL is diagnostic for diabetes
    if patient_data['Fasting_Glucose'] >= 126:
        return "High Risk (Immediate Screening Recommended - Rule 1)", 5.0

    # Priority Rule 2: High Risk based on combined score (Pre-diabetic zone)
    risk_score = 0
    
    # Risk factors for scoring
    if patient_data['Fasting_Glucose'] >= 100:
        risk_score += 2  # Impaired Fasting Glucose/Pre-diabetic
    if patient_data['BMI'] >= 30:
        risk_score += 1  # Obesity
    if patient_data['Age'] >= 45:
        risk_score += 1  # Age is a factor
    if patient_data['Family_History'] == 1:
        risk_score += 1  # First-degree relative with T2DM

    # Action based on risk score (Risk factors > 3 is a strong indicator)
    if risk_score >= 4:
        return "High Risk (Advanced Risk Factors - Rule 2)", risk_score
    elif risk_score == 3:
        return "Medium Risk (Elevated Risk Factors - Rule 3)", risk_score
    else:
        return "Low Risk (Routine Check - Rule 4)", risk_score

# --- 2. Decision Table-Based System (Lookup Table) ---

# Define the Decision Table (DataFrame)
data = {
    'Age_Group': ['<40', '40-60', '40-60', '40-60', '>60'],
    'BMI_Category': ['Normal', 'Obese', 'Overweight', 'Normal', 'Overweight'],
    'Family_History': [0, 1, 1, 0, 1],
    'Glucose_Category': ['Low', 'Medium', 'Medium', 'Low', 'High'],
    'Risk_Prediction': ['Low Risk', 'High Risk', 'Medium Risk', 'Low Risk', 'High Risk'],
    'Action': ['Routine Check', 'Immediate Screen', 'Lifestyle Plan', 'Routine Check', 'Immediate Screen']
}
decision_table = pd.DataFrame(data)

def categorize_patient_data(patient_data):
    """Converts patient numerical data into categorical labels for table lookup."""
    
    # Age Categorization
    if patient_data['Age'] < 40:
        age_cat = '<40'
    elif 40 <= patient_data['Age'] <= 60:
        age_cat = '40-60'
    else:
        age_cat = '>60'

    # BMI Categorization
    if patient_data['BMI'] < 25:
        bmi_cat = 'Normal'
    elif 25 <= patient_data['BMI'] < 30:
        bmi_cat = 'Overweight'
    else:
        bmi_cat = 'Obese'

    # Glucose Categorization
    if patient_data['Fasting_Glucose'] < 100:
        glucose_cat = 'Low'
    elif 100 <= patient_data['Fasting_Glucose'] < 126:
        glucose_cat = 'Medium'
    else:
        glucose_cat = 'High'
        
    return {
        'Age_Group': age_cat,
        'BMI_Category': bmi_cat,
        'Family_History': patient_data['Family_History'],
        'Glucose_Category': glucose_cat
    }

def decision_table_risk_model(patient_data, table):
    """Predicts risk by finding a matching row in the decision table."""
    
    # 1. Categorize the input data
    categories = categorize_patient_data(patient_data)
    
    # 2. Query the DataFrame for a match
    match = table[
        (table['Age_Group'] == categories['Age_Group']) & 
        (table['BMI_Category'] == categories['BMI_Category']) & 
        (table['Family_History'] == categories['Family_History']) & 
        (table['Glucose_Category'] == categories['Glucose_Category'])
    ]
    
    # 3. Return the result
    if not match.empty:
        # Return the Risk and Action from the first matching row
        risk = match['Risk_Prediction'].iloc[0]
        action = match['Action'].iloc[0]
        return f"{risk} - Action: {action}"
    else:
        # No exact rule match found
        return "Unclassified Risk - Action: Consult Protocol"

# =========================================================================
# === RUNNING THE MODELS FOR SAMPLE PATIENTS ================================
# =========================================================================

print("==================================================================")
print("             🎯 Diabetes Risk Model Comparison Output")
print("==================================================================")

# --- Define Sample Patients ---
patient_A = {'Fasting_Glucose': 130, 'BMI': 28, 'Age': 40, 'Family_History': 0, 'BP_Systolic': 120, 'BP_Diastolic': 80, 'LDL': 140}
patient_B = {'Fasting_Glucose': 95, 'BMI': 32, 'Age': 55, 'Family_History': 1, 'BP_Systolic': 110, 'BP_Diastolic': 70, 'LDL': 150}
patient_C = {'Fasting_Glucose': 115, 'BMI': 31, 'Age': 50, 'Family_History': 1, 'BP_Systolic': 120, 'BP_Diastolic': 80, 'LDL': 140}
patient_D = {'Fasting_Glucose': 90, 'BMI': 22, 'Age': 35, 'Family_History': 0, 'BP_Systolic': 110, 'BP_Diastolic': 70, 'LDL': 100}


## 1. Heuristic Rule-Based System Output (Expert System)
print("\n--- 1. Heuristic Rule-Based System Results ---")
print(f"Patient A (FG=130, BMI=28, Age=40): {heuristic_diabetes_risk_model(patient_A)}")
print(f"Patient B (FG=95, BMI=32, Age=55): {heuristic_diabetes_risk_model(patient_B)}")
print(f"Patient C (FG=115, BMI=31, Age=50): {heuristic_diabetes_risk_model(patient_C)}")
print(f"Patient D (FG=90, BMI=22, Age=35): {heuristic_diabetes_risk_model(patient_D)}")


## 2. Decision Table-Based System Output (Lookup Table)
print("\n--- 2. Decision Table-Based System Results ---")
print(f"Patient A (FG=130, BMI=28, Age=40): {decision_table_risk_model(patient_A, decision_table)}")
print(f"Patient B (FG=95, BMI=32, Age=55): {decision_table_risk_model(patient_B, decision_table)}")
print(f"Patient C (FG=115, BMI=31, Age=50): {decision_table_risk_model(patient_C, decision_table)}")
print(f"Patient D (FG=90, BMI=22, Age=35): {decision_table_risk_model(patient_D, decision_table)}")

print("==================================================================")