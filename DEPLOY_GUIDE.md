# 🚀 Complete GitHub + Deploy Guide

## Step 1: Get OpenWeatherMap API Key

1. Go to: **https://openweathermap.org/api**
2. Click "Sign Up" (top right)
3. Create free account
4. After login, go to: **https://home.openweathermap.org/api_keys**
5. Copy your API key (looks like: `a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6`)

**Note:** It may take 10-15 minutes to activate. Test at: 
```
http://api.openweathermap.org/data/2.5/weather?q=London&appid=YOUR_API_KEY
```

---

## Step 2: Prepare for GitHub

### Check .gitignore
Your `.gitignore` is already set up correctly - it will NOT upload:
- `__pycache__/`
- `.env` (environment variables)
- Virtual environments

### Important: PKL file
Your `health_impact_predictor.pkl` file WILL be uploaded (not in .gitignore).
If it's very large (>100MB), you'll need Git LFS:
```bash
git lfs install
git lfs track "*.pkl"
```

---

## Step 3: Push to GitHub

### A. Initialize Git (if not done)
```bash
cd "d:\ML AI321- FALL 25\Project_ml2025"
git init
```

### B. Add all files
```bash
git add .
```

### C. Create first commit
```bash
git commit -m "Initial commit: Health Risk Prediction API"
```

### D. Create GitHub Repository
1. Go to: **https://github.com/new**
2. Repository name: `health-risk-api` (or any name)
3. Make it **Public** or **Private**
4. **DO NOT** initialize with README (we already have one)
5. Click "Create repository"

### E. Push to GitHub
Copy the commands from GitHub, should be:
```bash
git remote add origin https://github.com/YOUR_USERNAME/health-risk-api.git
git branch -M main
git push -u origin main
```

---

## Step 4: Deploy to Railway (Easiest)

### Option A: Using Railway Web Interface

1. **Go to**: https://railway.app
2. **Sign up/Login** with GitHub
3. Click "**New Project**"
4. Select "**Deploy from GitHub repo**"
5. Select your `health-risk-api` repository
6. Railway will auto-detect the Dockerfile ✅
7. **Add Environment Variable:**
   - Click on your service
   - Go to "**Variables**" tab
   - Click "**+ New Variable**"
   - Name: `OPENWEATHER_API_KEY`
   - Value: `your_actual_api_key_here`
   - Click "Add"
8. **Deploy!** Railway will automatically build and deploy
9. Once deployed, click "**Deployment**" to see your URL
10. Your API will be at: `https://your-app.up.railway.app`
11. Test at: `https://your-app.up.railway.app/docs`

### Option B: Using Railway CLI
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login
railway login

# Link to project
railway init

# Add environment variable
railway variables set OPENWEATHER_API_KEY=your_api_key_here

# Deploy
railway up
```

---

## Step 5: Alternative - Deploy to Render

1. **Go to**: https://render.com
2. **Sign up/Login** with GitHub
3. Click "**New +**" → "**Web Service**"
4. Connect your GitHub repository
5. Configure:
   - **Name**: `health-risk-api`
   - **Environment**: `Docker`
   - **Region**: Choose closest to you
   - **Plan**: Free
6. **Add Environment Variable:**
   - Click "**Advanced**"
   - Add: `OPENWEATHER_API_KEY` = `your_api_key`
7. Click "**Create Web Service**"
8. Wait for deployment (5-10 minutes)
9. Your API will be at: `https://health-risk-api.onrender.com`
10. Test at: `https://health-risk-api.onrender.com/docs`

---

## Step 6: Test Your Deployed API

Once deployed, test it:

### Using Browser
1. Go to: `https://your-app-url/docs`
2. Click on `POST /predict`
3. Click "Try it out"
4. Use this JSON:
```json
{
  "city": "London",
  "age": 35,
  "gender": "male",
  "symptoms": ["fever", "cough"]
}
```
5. Click "Execute"
6. See the response!

### Using cURL
```bash
curl -X POST "https://your-app-url/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "city": "London",
    "age": 35,
    "gender": "male",
    "symptoms": ["fever", "cough"]
  }'
```

---

## Complete Steps Summary

✅ **Step 1:** Get OpenWeatherMap API key from https://openweathermap.org/api
✅ **Step 2:** Check your project is ready (already done!)
✅ **Step 3:** Push to GitHub
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/health-risk-api.git
git push -u origin main
```
✅ **Step 4:** Deploy to Railway
- Go to railway.app
- New Project → Deploy from GitHub
- Add environment variable: `OPENWEATHER_API_KEY`
- Deploy automatically!

✅ **Step 5:** Test at your deployment URL + `/docs`

---

## Troubleshooting

### API Key Not Working
- Wait 10-15 minutes after creating
- Test with: `http://api.openweathermap.org/data/2.5/weather?q=London&appid=YOUR_KEY`
- Make sure you copied the full key

### Large Model File Error
If your `.pkl` file is >100MB:
```bash
# Install Git LFS
git lfs install
git lfs track "*.pkl"
git add .gitattributes
git commit -m "Add Git LFS"
git push
```

### Deployment Fails
- Check Railway/Render logs
- Verify environment variable is set
- Make sure Dockerfile is in root directory

### Port Issues
Railway and Render automatically handle ports - no changes needed to your code!

---

## Next Steps After Deployment

1. **Get your URL** from Railway/Render
2. **Test the API** at `your-url/docs`
3. **Share with your team** - they can use the API!
4. **Monitor usage** in Railway/Render dashboard
5. **Update code**: Just push to GitHub, auto-deploys!

---

## Free Tier Limits

**OpenWeatherMap Free:**
- 1,000 calls/day
- 60 calls/minute

**Railway Free:**
- $5 free credits/month
- ~500 hours of uptime

**Render Free:**
- Unlimited web services
- Spins down after 15 min inactivity
- Spins up on request (slower first load)

---

**That's it! You're deployed! 🎉**
