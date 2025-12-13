import pandas as pd
import os

# Load symptom-disease data
SYMPTOM_DATA_PATH = os.path.join("app", "models", "symptoms_and_disease.csv")

try:
    aggregated_df = pd.read_csv(SYMPTOM_DATA_PATH)
    symptom_cols = [c for c in aggregated_df.columns if c != 'Disease']
    print(f"✓ Symptom data loaded successfully from {SYMPTOM_DATA_PATH}")
    print(f"  Found {len(symptom_cols)} symptoms and {len(aggregated_df)} diseases")
except FileNotFoundError:
    print(f"⚠ Warning: Symptom data file not found at {SYMPTOM_DATA_PATH}")
    aggregated_df = None
    symptom_cols = []
except Exception as e:
    print(f"⚠ Warning: Error loading symptom data: {e}")
    aggregated_df = None
    symptom_cols = []


def predict_symptom_risk(user_symptoms: list) -> tuple:
    """
    Predict health risk based on user-provided symptoms.
    
    Args:
        user_symptoms: List of symptom names reported by user
        
    Returns:
        tuple: (symptom_risk_score, list_of_matched_diseases)
    """
    if aggregated_df is None or len(user_symptoms) == 0:
        return 0.0, []
    
    # Normalize symptom names to lowercase
    user_symptoms = [s.lower().strip() for s in user_symptoms]
    
    score = 0
    matched_diseases = []

    for _, row in aggregated_df.iterrows():
        disease_symptoms = row[symptom_cols]
        
        # Count how many user symptoms match this disease
        matched = 0
        for symptom in user_symptoms:
            if symptom in symptom_cols and disease_symptoms[symptom] > 0:
                matched += 1
        
        if matched > 0:
            disease_name = row['Disease']
            matched_diseases.append({
                "disease": disease_name,
                "matched_symptoms": matched,
                "total_user_symptoms": len(user_symptoms)
            })
            
            # Calculate proportion of symptoms that matched
            total_disease_symptoms = disease_symptoms.sum()
            if total_disease_symptoms > 0:
                score += (matched / total_disease_symptoms) * 100

    # Normalize score to 0-100
    if len(matched_diseases) > 0:
        score = min(score / len(matched_diseases), 100)
    
    # Sort diseases by number of matched symptoms
    matched_diseases.sort(key=lambda x: x['matched_symptoms'], reverse=True)
    
    return round(score, 2), [d["disease"] for d in matched_diseases[:5]]  # Return top 5 diseases
