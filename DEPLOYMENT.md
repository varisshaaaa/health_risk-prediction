# 🚀 Deployment Commands Reference

## Local Development

### Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Set environment variable (Windows)
set OPENWEATHER_API_KEY=your_api_key_here

# Set environment variable (Linux/Mac)
export OPENWEATHER_API_KEY=your_api_key_here
```

### Run Application
```bash
# Run with auto-reload (development)
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Run in production mode
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Access API
- Main API: http://localhost:8000
- Interactive docs: http://localhost:8000/docs
- Alternative docs: http://localhost:8000/redoc

---

## Docker Deployment

### Build & Run
```bash
# Build Docker image
docker build -t health-risk-api .

# Run container
docker run -p 8000:8000 -e OPENWEATHER_API_KEY=your_api_key health-risk-api

# Run in detached mode
docker run -d -p 8000:8000 -e OPENWEATHER_API_KEY=your_api_key --name health-api health-risk-api

# View logs
docker logs health-api

# Stop container
docker stop health-api

# Remove container
docker rm health-api
```

### Docker Compose (Optional)
Create `docker-compose.yml`:
```yaml
version: '3.8'
services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - OPENWEATHER_API_KEY=${OPENWEATHER_API_KEY}
    restart: unless-stopped
```

Run with:
```bash
docker-compose up -d
docker-compose down
```

---

## Testing

### Run Tests
```bash
# Install test dependencies
pip install pytest pytest-cov

# Run all tests
pytest tests/ -v

# Run with coverage report
pytest tests/ --cov=app --cov-report=html

# View coverage
# Open htmlcov/index.html in browser
```

---

## GitHub & CI/CD Setup

### 1. Initialize Git Repository
```bash
git init
git add .
git commit -m "Initial commit: Health Risk Prediction API"
```

### 2. Create GitHub Repository
```bash
# Create repo on GitHub, then:
git remote add origin https://github.com/yourusername/health-risk-api.git
git branch -M main
git push -u origin main
```

### 3. Configure GitHub Secrets (for CI/CD)
Go to: Repository → Settings → Secrets and variables → Actions

Add these secrets:
- `DOCKER_USER`: Your Docker Hub username
- `DOCKER_PASS`: Your Docker Hub password/token

### 4. Auto-Deployment
Once secrets are configured, every push to main will:
- Run tests automatically
- Build Docker image
- Push to Docker Hub

---

## Cloud Deployment

### Railway
```bash
# 1. Install Railway CLI
npm install -g @railway/cli

# 2. Login
railway login

# 3. Initialize project
railway init

# 4. Add environment variable
railway variables set OPENWEATHER_API_KEY=your_api_key

# 5. Deploy
railway up
```

Or use the web interface:
1. Go to railway.app
2. Create new project from GitHub repo
3. Add environment variable: `OPENWEATHER_API_KEY`
4. Deploy automatically

### Render
1. Go to render.com
2. New → Web Service
3. Connect GitHub repository
4. Environment: Docker
5. Add environment variable: `OPENWEATHER_API_KEY`
6. Create Web Service

### Heroku
```bash
# 1. Login
heroku login

# 2. Create app
heroku create your-app-name

# 3. Set environment variable
heroku config:set OPENWEATHER_API_KEY=your_api_key

# 4. Deploy
git push heroku main
```

### AWS (EC2 with Docker)
```bash
# 1. SSH into EC2 instance
ssh -i your-key.pem ec2-user@your-instance-ip

# 2. Install Docker
sudo yum update -y
sudo yum install docker -y
sudo service docker start

# 3. Pull and run your image
docker pull yourusername/health-risk-api:latest
docker run -d -p 80:8000 -e OPENWEATHER_API_KEY=key yourusername/health-risk-api:latest
```

---

## Quick Test Commands

### cURL Tests
```bash
# Test root endpoint
curl http://localhost:8000/

# Test prediction endpoint
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "city": "London",
    "age": 35,
    "gender": "male",
    "symptoms": ["fever", "cough"]
  }'
```

### Python Test
```python
import requests

response = requests.post(
    "http://localhost:8000/predict",
    json={
        "city": "London",
        "age": 35,
        "gender": "male",
        "symptoms": ["fever", "cough"]
    }
)

print(response.json())
```

---

## Monitoring & Logs

### Local Logs
```bash
# With uvicorn
uvicorn app.main:app --log-level debug

# With Docker
docker logs -f health-api
```

### Production Logs
Most cloud platforms provide log viewing:
- Railway: `railway logs`
- Render: View in dashboard
- Heroku: `heroku logs --tail`

---

## Performance Optimization

### Production Settings
```bash
# Multiple workers for better performance
uvicorn app.main:app --workers 4 --host 0.0.0.0 --port 8000

# With Gunicorn (recommended for production)
pip install gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

---

## Troubleshooting

### Port already in use
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <pid> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

### Docker cleanup
```bash
# Remove all stopped containers
docker container prune

# Remove unused images
docker image prune

# Remove everything (careful!)
docker system prune -a
```

### Reset everything
```bash
# Stop all containers
docker stop $(docker ps -a -q)

# Remove all containers
docker rm $(docker ps -a -q)

# Remove all images
docker rmi $(docker images -q)
```
