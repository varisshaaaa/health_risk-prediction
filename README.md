# Health Risk Prediction API

A comprehensive FastAPI-based health risk prediction system that combines weather conditions, air quality data, age-gender factors, and symptom analysis to provide personalized health risk assessments.

## 🌟 Features

- **Weather & Air Quality Analysis**: Fetches real-time weather and air quality data using OpenWeatherMap API
- **ML-Based Health Impact Prediction**: Uses a trained machine learning model to predict health impact scores
- **Age-Gender Risk Assessment**: Calculates risk based on demographic factors
- **Symptom-Based Analysis**: Matches user-reported symptoms with disease database
- **Weighted Risk Scoring**: Combines multiple factors with configurable weights (75% age-gender, 25% health impact)
- **RESTful API**: Easy-to-use FastAPI endpoints with automatic documentation
- **Docker Support**: Containerized application for easy deployment
- **CI/CD Pipeline**: Automated testing and deployment with GitHub Actions

## 📋 Project Structure

```
health_risk_project/
│
├── app/                        # FastAPI application folder
│   ├── main.py                 # FastAPI entry point
│   ├── routes.py               # Routes for predictions
│   ├── utils.py                # Utility functions (fetch weather, preprocess input)
│   ├── models/                 # Folder to store models
│   │   ├── health_impact_predictor.pkl
│   │   └── symptoms_and_disease.csv
│   └── services/               # Business logic, ML prediction functions
│       ├── weather_model.py    # HealthImpactScore + Age/Gender risk logic
│       └── symptom_model.py    # Symptoms-based risk logic
│
├── data/                       # Raw & processed datasets
│   ├── air_quality_health_impact_data.csv
│   ├── air_quality_aqi_level.csv
│   ├── DiseaseAndSymptoms.csv
│   └── symptoms_and_disease.csv
│
├── tests/                      # Unit tests
│   └── test_api.py
│
├── .github/workflows/          # CI/CD workflow
│   └── deploy.yml
│
├── Dockerfile                  # Docker configuration
├── requirements.txt            # Python dependencies
├── README.md
└── .gitignore
```

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Docker (optional, for containerized deployment)
- OpenWeatherMap API key ([Get one here](https://openweathermap.org/api))

### Local Setup

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd Project_ml2025
   ```

2. **Set up environment variables**
   ```bash
   # Windows
   set OPENWEATHER_API_KEY=your_api_key_here
   
   # Linux/Mac
   export OPENWEATHER_API_KEY=your_api_key_here
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Place your model and data files**
   - Put `health_impact_predictor.pkl` in `app/models/`
   - Put `symptoms_and_disease.csv` in `app/models/`
   - Put your datasets in `data/` folder

5. **Run the application**
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

6. **Access the API**
   - API: http://localhost:8000
   - Interactive docs: http://localhost:8000/docs
   - Alternative docs: http://localhost:8000/redoc

### Docker Setup

1. **Build the Docker image**
   ```bash
   docker build -t health-risk-api .
   ```

2. **Run the container**
   ```bash
   docker run -p 8000:8000 -e OPENWEATHER_API_KEY=your_api_key_here health-risk-api
   ```

3. **Access the API**
   - Open http://localhost:8000/docs in your browser

## 📖 API Usage

### Predict Health Risk

**Endpoint:** `POST /predict`

**Request Body:**
```json
{
  "city": "London",
  "age": 35,
  "gender": "male",
  "symptoms": ["fever", "cough", "headache"]
}
```

**Response:**
```json
{
  "health_score": 42.5,
  "age_gender_score": 50.0,
  "final_score": 48.75,
  "risk_label": "Moderate Risk",
  "symptom_score": 35.2,
  "symptom_diseases": ["Common Cold", "Influenza", "COVID-19"],
  "combined_score": 37.91
}
```

**Response Fields:**
- `health_score`: ML model prediction based on weather/air quality (0-100)
- `age_gender_score`: Risk based on age and gender (0-100)
- `final_score`: Weighted average (75% age-gender + 25% health impact)
- `risk_label`: Risk category (Low/Moderate/High/Very High)
- `symptom_score`: Risk based on symptoms (0-100)
- `symptom_diseases`: Top 5 matching diseases
- `combined_score`: Combined score with symptom analysis (20% final + 80% symptom)

## 🧪 Testing

Run the test suite:

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=app --cov-report=html
```

## 🔧 Configuration

### Environment Variables

- `OPENWEATHER_API_KEY`: Your OpenWeatherMap API key (required)

### Model Requirements

The application expects the following files:

1. **health_impact_predictor.pkl**: Trained ML model for health impact prediction
   - Input features: Temperature, Humidity, Wind_Speed, PM2_5, PM10, NO2, SO2, O3, CO
   - Output: Health impact score (0-100)

2. **symptoms_and_disease.csv**: Symptom-disease mapping
   - Format: Disease column + binary columns for each symptom

## 📊 Risk Calculation Logic

### 1. Health Impact Score (ML Model)
- Fetches real-time weather data (temperature, humidity, wind speed)
- Fetches air quality data (PM2.5, PM10, NO2, SO2, O3, CO)
- Uses trained ML model for prediction

### 2. Age-Gender Risk Score
- Age-based risk tiers (children and elderly have higher risk)
- Gender adjustments (males +5%, females -5% if <60 years)
- Range: 10-95%

### 3. Overall Risk Score
- **Formula**: `0.25 × health_score + 0.75 × age_gender_score`
- Higher weightage given to age-gender factors
- Risk categories:
  - Low Risk: <30
  - Moderate Risk: 30-59
  - High Risk: 60-79
  - Very High Risk: ≥80

### 4. Symptom-Based Risk (Optional)
- Matches symptoms with disease database
- Returns top matching diseases
- Combined with overall score (80% symptom, 20% weather/age)

## 🚢 Deployment

### Deploy to Docker Hub

The CI/CD pipeline automatically builds and pushes to Docker Hub on every push to main branch.

**Setup:**
1. Add GitHub secrets:
   - `DOCKER_USER`: Your Docker Hub username
   - `DOCKER_PASS`: Your Docker Hub password/token

2. Push to main branch - the workflow will:
   - Run tests
   - Build Docker image
   - Push to Docker Hub

### Deploy to Cloud Platforms

#### Railway
1. Create new project on Railway
2. Connect your GitHub repository
3. Add environment variable: `OPENWEATHER_API_KEY`
4. Railway will auto-deploy using the Dockerfile

#### Render
1. Create new Web Service
2. Connect repository
3. Environment: Docker
4. Add environment variable: `OPENWEATHER_API_KEY`

#### AWS/GCP/Azure
Use the Docker image from Docker Hub:
```bash
docker pull <your-dockerhub-username>/health-risk-api:latest
docker run -p 8000:8000 -e OPENWEATHER_API_KEY=<key> <your-dockerhub-username>/health-risk-api:latest
```

## 🔍 Example Use Cases

1. **Personal Health Monitoring**: Check your health risk before outdoor activities
2. **Travel Planning**: Assess health risks in different cities
3. **Elderly Care**: Monitor risk levels for vulnerable populations
4. **Disease Risk Assessment**: Identify potential diseases based on symptoms

## 🛠️ Development

### Adding New Features

1. **New prediction model**: Add to `app/services/`
2. **New endpoints**: Update `app/routes.py`
3. **New utilities**: Add to `app/utils.py`

### Code Quality

```bash
# Format code
pip install black
black app/ tests/

# Lint code
pip install flake8
flake8 app/ tests/

# Type checking
pip install mypy
mypy app/
```

## 📝 License

This project is licensed under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 🐛 Troubleshooting

### Common Issues

**API Key Error**: Make sure `OPENWEATHER_API_KEY` environment variable is set

**Model Not Found**: Ensure `health_impact_predictor.pkl` is in `app/models/` directory

**Import Errors**: Run `pip install -r requirements.txt` to install all dependencies

**Port Already in Use**: Change the port with `uvicorn app.main:app --port 8001`

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

**Built with ❤️ using FastAPI, scikit-learn, and OpenWeatherMap API**
