# 🚀 Complete Deployment Guide

## Step-by-Step Deployment to Vercel & GitHub

### Prerequisites
- GitHub account
- Vercel account (free)
- Git installed
- Python 3.8+

---

## Part 1: GitHub Setup

### 1. Create GitHub Repository

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Quora Duplicate Detector"

# Create repo on GitHub (via web interface)
# Then connect local to remote:
git remote add origin https://github.com/YOUR_USERNAME/quora-duplicate-detector.git

# Push to GitHub
git push -u origin main
```

### 2. Repository Structure
```
quora-duplicate-detector/
├── app.py                  # Main Flask application
├── monitoring.py           # Monitoring & A/B testing
├── requirements.txt        # Python dependencies
├── Dockerfile             # Docker configuration
├── docker-compose.yml     # Docker Compose setup
├── vercel.json           # Vercel configuration
├── README.md             # Project documentation
├── API_DOCUMENTATION.md  # API docs
├── BLOG_POST.md          # Blog post
├── .gitignore            # Git ignore rules
├── templates/
│   └── index.html        # Frontend UI
├── tests/
│   └── test_app.py       # Unit tests
├── .github/
│   └── workflows/
│       └── ci-cd.yml     # CI/CD pipeline
├── model.pkl             # Trained model
└── cv.pkl                # Vectorizer (if needed)
```

---

## Part 2: Vercel Deployment

### Method 1: Vercel CLI (Recommended)

#### Step 1: Install Vercel CLI
```bash
npm install -g vercel
```

#### Step 2: Login to Vercel
```bash
vercel login
```

#### Step 3: Deploy
```bash
# From project root
vercel

# For production
vercel --prod
```

#### Step 4: Configure Environment Variables
```bash
vercel env add FLASK_ENV production
vercel env add PORT 5000
```

### Method 2: Vercel Dashboard

1. Go to [vercel.com](https://vercel.com)
2. Click "New Project"
3. Import your GitHub repository
4. Configure:
   - Framework Preset: Other
   - Build Command: (leave empty)
   - Output Directory: (leave empty)
5. Add Environment Variables:
   - `FLASK_ENV=production`
6. Click "Deploy"

---

## Part 3: Vercel Configuration

### vercel.json Explained

```json
{
  "version": 2,
  "builds": [
    {
      "src": "app.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "app.py"
    }
  ]
}
```

**Important Notes:**
- Vercel has a 50MB deployment size limit
- Serverless functions have 10-second timeout (Hobby plan)
- Use Pro plan for longer timeouts

---

## Part 4: Model File Handling

### Option 1: Include in Repository (if < 50MB)
```bash
git add model.pkl
git commit -m "Add trained model"
git push
```

### Option 2: External Storage (if > 50MB)
```python
# In app.py
import requests
import pickle

def load_model_from_url():
    url = "https://your-storage.com/model.pkl"
    response = requests.get(url)
    model = pickle.loads(response.content)
    return model

model = load_model_from_url()
```

**Storage Options:**
- AWS S3
- Google Cloud Storage
- Dropbox
- GitHub Releases

---

## Part 5: CI/CD Setup

### GitHub Actions Configuration

The `.github/workflows/ci-cd.yml` file automates:
1. Testing on every push
2. Docker image building
3. Deployment to Vercel

### Required Secrets

Add these in GitHub Settings → Secrets:

```
VERCEL_TOKEN          # From vercel.com/account/tokens
VERCEL_ORG_ID         # From .vercel/project.json
VERCEL_PROJECT_ID     # From .vercel/project.json
DOCKER_USERNAME       # Docker Hub username
DOCKER_PASSWORD       # Docker Hub password
```

### Get Vercel Tokens
```bash
# Link project first
vercel link

# Tokens are in .vercel/project.json
cat .vercel/project.json
```

---

## Part 6: Docker Deployment (Alternative)

### Build and Run Locally
```bash
# Build image
docker build -t quora-detector .

# Run container
docker run -p 5000:5000 quora-detector

# Test
curl http://localhost:5000/health
```

### Docker Compose
```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### Push to Docker Hub
```bash
# Login
docker login

# Tag image
docker tag quora-detector YOUR_USERNAME/quora-detector:latest

# Push
docker push YOUR_USERNAME/quora-detector:latest
```

---

## Part 7: Custom Domain Setup

### On Vercel

1. Go to Project Settings → Domains
2. Add your domain: `yourdomain.com`
3. Configure DNS:
   ```
   Type: CNAME
   Name: @
   Value: cname.vercel-dns.com
   ```
4. Wait for DNS propagation (5-30 minutes)

---

## Part 8: Monitoring Setup

### Add Monitoring Endpoints

```python
# In app.py
from monitoring import monitor, performance

@app.route('/admin/stats')
def admin_stats():
    return jsonify({
        'monitoring': monitor.get_statistics(),
        'performance': performance.get_metrics()
    })
```

### External Monitoring Tools

**UptimeRobot** (Free)
- Monitor uptime
- Get alerts
- Status page

**Sentry** (Error Tracking)
```bash
pip install sentry-sdk[flask]
```

```python
import sentry_sdk
from sentry_sdk.integrations.flask import FlaskIntegration

sentry_sdk.init(
    dsn="YOUR_SENTRY_DSN",
    integrations=[FlaskIntegration()]
)
```

---

## Part 9: Performance Optimization

### 1. Enable Caching
```python
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@app.route('/predict', methods=['POST'])
@cache.cached(timeout=300, query_string=True)
def predict():
    # Your code
```

### 2. Compress Responses
```python
from flask_compress import Compress

Compress(app)
```

### 3. Add CDN
- Use Vercel's built-in CDN
- Or Cloudflare for additional caching

---

## Part 10: Testing Deployment

### Health Check
```bash
curl https://your-app.vercel.app/health
```

### Test Prediction
```bash
curl -X POST https://your-app.vercel.app/predict \
  -H "Content-Type: application/json" \
  -d '{
    "question1": "What is AI?",
    "question2": "Explain artificial intelligence"
  }'
```

### Load Testing
```bash
# Install Apache Bench
apt-get install apache2-utils

# Run load test
ab -n 1000 -c 10 https://your-app.vercel.app/health
```

---

## Part 11: Troubleshooting

### Common Issues

#### 1. "Module not found" Error
```bash
# Ensure all dependencies in requirements.txt
pip freeze > requirements.txt
```

#### 2. "Function timeout" Error
- Optimize model loading
- Use smaller model
- Upgrade Vercel plan

#### 3. "Deployment size exceeded"
- Remove unnecessary files
- Use .vercelignore
- Store model externally

#### 4. "CORS Error"
```python
from flask_cors import CORS
CORS(app)
```

---

## Part 12: Post-Deployment Checklist

- [ ] Test all API endpoints
- [ ] Verify frontend loads correctly
- [ ] Check mobile responsiveness
- [ ] Test error handling
- [ ] Monitor logs for errors
- [ ] Set up uptime monitoring
- [ ] Add custom domain (optional)
- [ ] Enable HTTPS (automatic on Vercel)
- [ ] Update README with live URL
- [ ] Share on LinkedIn/Twitter
- [ ] Add to portfolio website

---

## Part 13: Maintenance

### Regular Tasks

**Weekly:**
- Check error logs
- Monitor performance metrics
- Review user feedback

**Monthly:**
- Update dependencies
- Retrain model with new data
- Optimize based on usage patterns

**Quarterly:**
- Security audit
- Performance review
- Feature additions

---

## Part 14: Scaling Strategy

### When to Scale

**Indicators:**
- Response time > 500ms
- Error rate > 1%
- CPU usage > 80%
- Memory usage > 80%

### Scaling Options

1. **Vertical Scaling**
   - Upgrade Vercel plan
   - Increase function memory

2. **Horizontal Scaling**
   - Vercel auto-scales
   - Add load balancer

3. **Database Caching**
   - Redis for predictions
   - PostgreSQL for logs

---

## Part 15: Cost Estimation

### Vercel Pricing

**Hobby (Free)**
- 100GB bandwidth/month
- Unlimited deployments
- Automatic HTTPS
- **Cost: $0**

**Pro ($20/month)**
- 1TB bandwidth
- Advanced analytics
- Team collaboration
- **Cost: $20/month**

### Total Monthly Cost
- Vercel: $0-20
- Domain: $10-15/year
- Monitoring: $0 (free tiers)
- **Total: $0-25/month**

---

## Support & Resources

### Documentation
- [Vercel Docs](https://vercel.com/docs)
- [Flask Docs](https://flask.palletsprojects.com/)
- [Docker Docs](https://docs.docker.com/)

### Community
- [Vercel Discord](https://vercel.com/discord)
- [Stack Overflow](https://stackoverflow.com/questions/tagged/vercel)

### Contact
- Email: your.email@example.com
- GitHub Issues: [Report Bug](https://github.com/yourusername/quora-detector/issues)

---

## Conclusion

You now have a production-ready ML application deployed on Vercel with:
✅ CI/CD pipeline  
✅ Monitoring  
✅ Documentation  
✅ Testing  
✅ Scalability  

**Next Steps:**
1. Share your project
2. Add to resume
3. Write blog post
4. Get feedback
5. Iterate and improve

---

**Good luck with your deployment! 🚀**
