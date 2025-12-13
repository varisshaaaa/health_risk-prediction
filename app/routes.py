from fastapi import APIRouter
from pydantic import BaseModel
from app.services.weather_model import predict_health_risk
from app.services.symptom_model import predict_symptom_risk

router = APIRouter()

class UserInput(BaseModel):
    city: str
    age: int
    gender: str
    symptoms: list[str] = []

@router.post("/predict")
def predict_risk(data: UserInput):
    health_score, age_gender_score, final_score, risk_label = predict_health_risk(
        data.city, data.age, data.gender
    )

    symptom_score, symptom_diseases = predict_symptom_risk(data.symptoms)

    # Combine scores with weights (symptoms heavier)
    combined_score = 0.2*final_score + 0.8*symptom_score

    return {
        "health_score": health_score,
        "age_gender_score": age_gender_score,
        "final_score": final_score,
        "risk_label": risk_label,
        "symptom_score": symptom_score,
        "symptom_diseases": symptom_diseases,
        "combined_score": combined_score
    }
