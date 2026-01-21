# ⚡ Quick Start Guide

Get your Quora Duplicate Detector running in 5 minutes!

## 🚀 Local Development

### 1. Clone & Setup (2 minutes)

```bash
# Clone repository
git clone https://github.com/yourusername/quora-duplicate-detector.git
cd quora-duplicate-detector

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Run Application (1 minute)

```bash
# Start Flask server
python app.py
```

### 3. Test It! (2 minutes)

Open browser: `http://localhost:5000`

**Try these examples:**

**Example 1 - Duplicates:**
- Q1: "What is machine learning?"
- Q2: "Can you explain machine learning?"
- Expected: ✅ Duplicate (85%+ confidence)

**Example 2 - Not Duplicates:**
- Q1: "How to learn Python?"
- Q2: "Best way to study Java?"
- Expected: ❌ Not Duplicate (70%+ confidence)

---

## 🐳 Docker (Alternative)

```bash
# Build and run
docker build -t quora-detector .
docker run -p 5000:5000 quora-detector

# Or use docker-compose
docker-compose up
```

---

## ☁️ Deploy to Vercel (5 minutes)

### Option 1: Vercel CLI

```bash
# Install Vercel CLI
npm install -g vercel

# Login
vercel login

# Deploy
vercel --prod
```

### Option 2: GitHub Integration

1. Push code to GitHub
2. Go to [vercel.com](https://vercel.com)
3. Click "New Project"
4. Import your GitHub repo
5. Click "Deploy"

**Done! Your app is live! 🎉**

---

## 📝 API Testing

### Using cURL

```bash
# Health check
curl http://localhost:5000/health

# Predict
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "question1": "What is AI?",
    "question2": "Explain artificial intelligence"
  }'
```

### Using Python

```python
import requests

url = "http://localhost:5000/predict"
data = {
    "question1": "What is AI?",
    "question2": "Explain artificial intelligence"
}

response = requests.post(url, json=data)
print(response.json())
```

### Using JavaScript

```javascript
fetch('http://localhost:5000/predict', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({
        question1: 'What is AI?',
        question2: 'Explain artificial intelligence'
    })
})
.then(r => r.json())
.then(data => console.log(data));
```

---

## 🧪 Run Tests

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run tests
pytest tests/

# With coverage
pytest --cov=app tests/
```

---

## 🔧 Configuration

### Environment Variables

Create `.env` file:

```bash
FLASK_ENV=development
PORT=5000
MODEL_PATH=model.pkl
LOG_LEVEL=INFO
```

### Custom Port

```bash
# Windows
set PORT=8000 && python app.py

# Mac/Linux
PORT=8000 python app.py
```

---

## 📊 Monitor Your App

### View Logs

```bash
# Real-time logs
tail -f app.log

# Last 100 lines
tail -n 100 app.log
```

### Check Statistics

```bash
curl http://localhost:5000/metrics
```

---

## 🐛 Troubleshooting

### Issue: "Module not found"

```bash
pip install -r requirements.txt
```

### Issue: "Port already in use"

```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Mac/Linux
lsof -ti:5000 | xargs kill -9
```

### Issue: "Model file not found"

Make sure `model.pkl` is in the project root:

```bash
ls -la model.pkl
```

---

## 📚 Next Steps

1. ✅ **Customize UI** - Edit `templates/index.html`
2. ✅ **Add Features** - Modify `app.py`
3. ✅ **Deploy** - Follow `DEPLOYMENT_GUIDE.md`
4. ✅ **Monitor** - Set up monitoring
5. ✅ **Share** - Add to portfolio

---

## 🆘 Need Help?

- **Documentation**: See `README.md`
- **API Docs**: See `API_DOCUMENTATION.md`
- **Deployment**: See `DEPLOYMENT_GUIDE.md`
- **Issues**: [GitHub Issues](https://github.com/yourusername/quora-detector/issues)
- **Email**: your.email@example.com

---

## 🎯 Success Checklist

- [ ] App runs locally
- [ ] Tests pass
- [ ] API responds correctly
- [ ] UI loads properly
- [ ] Deployed to Vercel
- [ ] Custom domain configured (optional)
- [ ] Monitoring set up
- [ ] Added to portfolio
- [ ] Shared on LinkedIn

---

**You're all set! Happy coding! 🚀**
