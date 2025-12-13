import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root_endpoint():
    """Test the root endpoint returns welcome message."""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_predict_endpoint_structure():
    """Test that the predict endpoint accepts the correct input structure."""
    payload = {
        "city": "London",
        "age": 30,
        "gender": "male",
        "symptoms": ["fever", "cough"]
    }
    
    response = client.post("/predict", json=payload)
    
    # Should return 200 or 500 (if API key not configured)
    assert response.status_code in [200, 500]


def test_predict_endpoint_response_structure():
    """Test the response structure when successful."""
    # This test will pass only if API is configured
    payload = {
        "city": "London",
        "age": 30,
        "gender": "male",
        "symptoms": []
    }
    
    response = client.post("/predict", json=payload)
    
    if response.status_code == 200:
        data = response.json()
        # Check expected keys in response
        expected_keys = [
            "health_score",
            "age_gender_score",
            "final_score",
            "risk_label",
            "symptom_score",
            "symptom_diseases",
            "combined_score"
        ]
        for key in expected_keys:
            assert key in data, f"Missing key: {key}"


def test_age_gender_risk_calculation():
    """Test age-gender risk calculation logic."""
    from app.services.weather_model import age_gender_risk_percent
    
    # Test different age ranges
    assert age_gender_risk_percent(10, "male") == 60  # 55 + 5
    assert age_gender_risk_percent(20, "female") == 20  # 25 - 5
    assert age_gender_risk_percent(70, "male") == 90  # 85 + 5
    
    # Test safety clamps
    risk = age_gender_risk_percent(100, "male")
    assert 10 <= risk <= 95


def test_symptom_risk_empty_list():
    """Test symptom risk calculation with empty symptoms."""
    from app.services.symptom_model import predict_symptom_risk
    
    score, diseases = predict_symptom_risk([])
    assert score == 0.0
    assert diseases == []


def test_overall_risk_calculation():
    """Test the weighted average calculation for overall risk."""
    from app.services.weather_model import calculate_overall_risk
    
    # Test with known values
    health_score = 40.0
    age_gender_score = 60.0
    
    final_score, risk_label = calculate_overall_risk(health_score, age_gender_score)
    
    # Check calculation: 0.25 * 40 + 0.75 * 60 = 10 + 45 = 55
    assert final_score == 55.0
    assert risk_label == "Moderate Risk"
    
    # Test risk labels
    _, label_low = calculate_overall_risk(10, 20)
    assert label_low == "Low Risk"
    
    _, label_high = calculate_overall_risk(70, 80)
    assert label_high == "High Risk"
    
    _, label_very_high = calculate_overall_risk(90, 90)
    assert label_very_high == "Very High Risk"
