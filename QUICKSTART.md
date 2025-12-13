# Health Risk Prediction API - Quick Start Guide

## 🎯 Your Project Overview

Your health risk prediction API combines:
1. **Weather & Air Quality** → Health Impact Score (via ML model)
2. **Age & Gender** → Age-Gender Risk Score (via logic)
3. **Symptoms** → Symptom Risk Score (disease matching)

**Final Score = 0.75 × Age-Gender Risk + 0.25 × Health Impact**

## 📦 What You Need to Add

Before running the application, you need to place these files:

1. **Your trained ML model:**
   - File: `health_impact_predictor.pkl`
   - Location: `app/models/health_impact_predictor.pkl`
   - This is the model you trained for predicting health impact from weather/air quality

2. **Your symptom-disease dataset:**
   - File: `symptoms_and_disease.csv` (or your actual filename)
   - Location: `app/models/symptoms_and_disease.csv`
   - Format: One column for "Disease", binary columns for each symptom
   - A sample file has been created, replace it with your actual data

3. **Get OpenWeatherMap API Key:**
   - Sign up at: https://openweathermap.org/api
   - Get your free API key
   - Set environment variable: `OPENWEATHER_API_KEY=your_key`

## ⚡ Quick Start Commands

### Option 1: Run Locally

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set API key (Windows)
set OPENWEATHER_API_KEY=your_actual_api_key

# 3. Run the application
uvicorn app.main:app --reload --port 8000

# 4. Open browser
# Visit: http://localhost:8000/docs
```

### Option 2: Run with Docker

```bash
# 1. Build Docker image
docker build -t health-risk-api .

# 2. Run container
docker run -p 8000:8000 -e OPENWEATHER_API_KEY=your_actual_api_key health-risk-api

# 3. Open browser
# Visit: http://localhost:8000/docs
```

## 🧪 Test the API

Once running, go to http://localhost:8000/docs and test with:

```json
{
  "city": "London",
  "age": 35,
  "gender": "male",
  "symptoms": ["fever", "cough", "headache"]
}
```

You'll get:
- `health_score`: From your ML model (weather/air quality)
- `age_gender_score`: Based on age (35) and gender (male)
- `final_score`: 0.75 × age_gender + 0.25 × health (as you specified!)
- `risk_label`: Low/Moderate/High/Very High Risk
- `symptom_score`: Based on symptom matching
- `symptom_diseases`: Matching diseases

## 📁 Current File Structure

```
✅ Created Files:
├── app/
│   ├── main.py                 ✓ FastAPI app
│   ├── routes.py               ✓ API endpoints
│   ├── utils.py                ✓ Weather/AQ fetching
│   ├── services/
│   │   ├── weather_model.py    ✓ ML prediction + age-gender logic
│   │   └── symptom_model.py    ✓ Symptom matching
│   └── models/
│       └── symptoms_and_disease.csv  ✓ Sample (replace with yours!)
│
├── tests/
│   └── test_api.py             ✓ Test suite
│
├── .github/workflows/
│   └── deploy.yml              ✓ CI/CD pipeline
│
├── Dockerfile                  ✓ Docker config
├── requirements.txt            ✓ Dependencies
├── README.md                   ✓ Full documentation
├── .gitignore                  ✓ Git exclusions
└── .env.example                ✓ Config template

❗ You Need to Add:
├── app/models/
│   └── health_impact_predictor.pkl  ← Your trained model
```

## 🚀 Deployment Ready

When you're ready to deploy:

1. **GitHub**: Push to GitHub repository
2. **Docker Hub**: Configure secrets (DOCKER_USER, DOCKER_PASS)
3. **Railway/Render**: Connect repo, add OPENWEATHER_API_KEY env var
4. Auto-deploys on every push!

## 💡 Key Features Implemented

✅ Weather API integration (OpenWeatherMap)
✅ Air quality data fetching
✅ ML model prediction with fallback
✅ Age-gender risk calculation (your exact logic!)
✅ Weighted averaging (75% age-gender, 25% health)
✅ Symptom-disease matching
✅ Docker containerization
✅ CI/CD pipeline
✅ Comprehensive tests
✅ API documentation (auto-generated)

## 🔧 Next Steps

1. Copy your `health_impact_predictor.pkl` to `app/models/`
2. Update `symptoms_and_disease.csv` with your actual data
3. Get OpenWeatherMap API key
4. Run locally and test
5. Deploy to your preferred platform

Any questions? Check the full README.md!
