import joblib
import pandas as pd
import os
from app.utils import fetch_weather_data, fetch_air_quality_data, preprocess_weather_input


# Load the trained health impact predictor model
MODEL_PATH = os.path.join("app", "models", "health_impact_predictor.pkl")

try:
    model = joblib.load(MODEL_PATH)
    print(f"✓ Model loaded successfully from {MODEL_PATH}")
except FileNotFoundError:
    print(f"⚠ Warning: Model file not found at {MODEL_PATH}")
    model = None
except Exception as e:
    print(f"⚠ Warning: Error loading model: {e}")
    model = None


def age_gender_risk_percent(age: int, gender: str) -> float:
    """
    Calculate risk percentage based on age and gender.
    
    Args:
        age: User's age
        gender: User's gender (male/female)
        
    Returns:
        float: Risk percentage (10-95)
    """
    gender = gender.lower()

    # Base risk by age
    if age <= 12:
        base_risk = 55
    elif age <= 25:
        base_risk = 25
    elif age <= 39:
        base_risk = 30
    elif age <= 49:
        base_risk = 45
    elif age <= 59:
        base_risk = 60
    elif age <= 69:
        base_risk = 75
    else:
        base_risk = 85

    # Gender adjustment
    if gender == "male":
        gender_adjust = 5
    else:  # female
        gender_adjust = -5 if age < 60 else 0

    risk = base_risk + gender_adjust

    # Safety clamp
    return max(10, min(95, risk))


def predict_health_impact_score(features: dict) -> float:
    """
    Predict health impact score using the trained ML model.
    
    Args:
        features: Dictionary containing weather and air quality features
        
    Returns:
        float: Predicted health impact score
    """
    if model is None:
        # Fallback: simple heuristic based on air quality
        pm2_5 = features.get("PM2_5", 0)
        pm10 = features.get("PM10", 0)
        
        # Simple scoring based on PM levels
        if pm2_5 < 12 and pm10 < 54:
            return 20  # Good
        elif pm2_5 < 35.4 and pm10 < 154:
            return 40  # Moderate
        elif pm2_5 < 55.4 and pm10 < 254:
            return 60  # Unhealthy for sensitive groups
        elif pm2_5 < 150.4 and pm10 < 354:
            return 75  # Unhealthy
        else:
            return 90  # Very unhealthy
    
    # Use the trained model for prediction
    try:
        # Convert features to DataFrame
        df = pd.DataFrame([features])
        
        # Make prediction
        prediction = model.predict(df)[0]
        
        # Ensure score is between 0-100
        return max(0, min(100, float(prediction)))
        
    except Exception as e:
        print(f"Error during prediction: {e}")
        # Fallback to heuristic
        return 50.0


def calculate_overall_risk(health_score: float, age_gender_score: float) -> tuple:
    """
    Calculate overall risk score with weighted average.
    Give 0.75 weightage to age_gender_risk and 0.25 to health_impact_score.
    
    Args:
        health_score: Health impact score from ML model
        age_gender_score: Age and gender based risk score
        
    Returns:
        tuple: (final_score, risk_label)
    """
    # Weighted average: 75% age-gender, 25% health impact
    final_score = (0.25 * health_score) + (0.75 * age_gender_score)
    
    # Determine risk label
    if final_score < 30:
        risk_label = "Low Risk"
    elif final_score < 60:
        risk_label = "Moderate Risk"
    elif final_score < 80:
        risk_label = "High Risk"
    else:
        risk_label = "Very High Risk"
    
    return round(final_score, 2), risk_label


def predict_health_risk(city: str, age: int, gender: str):
    """
    Main function to predict health risk for a user in a specific city.
    
    Args:
        city: Name of the city
        age: User's age
        gender: User's gender
        
    Returns:
        tuple: (health_impact_score, age_gender_score, final_score, risk_label)
    """
    # Fetch weather and air quality data
    weather_data = fetch_weather_data(city)
    air_quality = fetch_air_quality_data(city)
    
    # Preprocess for model input
    features = preprocess_weather_input(weather_data, air_quality)
    
    # Predict health impact score
    health_impact_score = predict_health_impact_score(features)
    
    # Calculate age-gender risk
    age_gender_score = age_gender_risk_percent(age, gender)
    
    # Calculate overall risk
    final_score, risk_label = calculate_overall_risk(health_impact_score, age_gender_score)
    
    return health_impact_score, age_gender_score, final_score, risk_label
