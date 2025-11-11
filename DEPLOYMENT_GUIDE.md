# 🚀 Blood Smear Analysis - Deployment Guide

## Deployment Options

Your application has 3 components:
1. **Frontend** (HTML/CSS/JS) - Static files
2. **Backend** (Flask/Python) - API server
3. **Database** (MongoDB Atlas) - Already deployed ✅

---

## 🎯 Recommended Deployment Strategy

### **Option 1: Render (Easiest - Recommended)**
- ✅ Free tier available
- ✅ Supports Python/Flask
- ✅ Easy deployment from GitHub
- ✅ Automatic HTTPS
- ⚠️ Model loading might be slow (large file)

### **Option 2: Railway**
- ✅ Free tier with credit
- ✅ Excellent for Python apps
- ✅ Fast deployment
- ✅ Good for ML models

### **Option 3: Vercel (Frontend) + Render (Backend)**
- ✅ Best performance
- ✅ Vercel for static frontend
- ✅ Render for Flask backend
- ⚠️ Requires separate deployments

### **Option 4: PythonAnywhere**
- ✅ Python-focused hosting
- ✅ Free tier available
- ✅ Good for Flask apps
- ⚠️ Limited resources on free tier

---

## 📦 Pre-Deployment Checklist

- [x] MongoDB Atlas configured
- [x] Environment variables in `.env`
- [x] Requirements.txt exists
- [ ] Push code to GitHub
- [ ] Update MongoDB connection for production
- [ ] Test all endpoints locally

---

## 🔧 Option 1: Deploy to Render (Recommended)

### Step 1: Prepare Your Code

1. **Update requirements.txt** (add werkzeug):
```txt
torch
torchvision
transformers
flask
flask-cors
pymongo
pillow
numpy
gunicorn
python-dotenv
werkzeug
```

2. **Create `render.yaml`** (for automatic deployment)

3. **Push to GitHub**

### Step 2: Deploy on Render

1. Go to https://render.com/
2. Sign up/Login (use GitHub)
3. Click "New +" → "Web Service"
4. Connect your GitHub repository
5. Configure:
   - **Name:** blood-smear-analysis
   - **Environment:** Python 3
   - **Build Command:** `pip install -r backend/requirements.txt`
   - **Start Command:** `gunicorn --chdir backend app:app`
   - **Instance Type:** Free

6. Add Environment Variables:
   - `MONGO_URI_ATLAS`: Your MongoDB Atlas connection string
   - `MONGODB_DB_NAME`: bloodsmear

7. Click "Create Web Service"

### Step 3: Access Your App
- URL: `https://blood-smear-analysis.onrender.com`

---

## 🔧 Option 2: Deploy to Railway

### Step 1: Install Railway CLI

```bash
npm install -g @railway/cli
```

### Step 2: Login and Deploy

```bash
railway login
cd bloodsmearimageanalysisproject/project
railway init
railway up
```

### Step 3: Add Environment Variables

```bash
railway variables set MONGO_URI_ATLAS="your-connection-string"
railway variables set MONGODB_DB_NAME="bloodsmear"
```

### Step 4: Get URL

```bash
railway domain
```

---

## 🔧 Option 3: Vercel (Frontend) + Render (Backend)

### Frontend on Vercel:

1. Go to https://vercel.com/
2. Import your GitHub repository
3. Configure:
   - **Framework:** Other
   - **Root Directory:** `public`
   - **Build Command:** (leave empty)
   - **Output Directory:** `.`

4. Add Environment Variable:
   - `VITE_API_URL`: Your Render backend URL

### Backend on Render:
Follow Option 1 steps above

### Update Frontend API Calls:
Update all API calls to use your Render backend URL

---

## 🔧 Option 4: PythonAnywhere

### Step 1: Sign Up
1. Go to https://www.pythonanywhere.com/
2. Create free account

### Step 2: Upload Code
1. Use "Files" tab to upload your project
2. Or clone from GitHub:
```bash
git clone https://github.com/yourusername/your-repo.git
```

### Step 3: Create Virtual Environment
```bash
mkvirtualenv --python=/usr/bin/python3.10 bloodsmear
pip install -r backend/requirements.txt
```

### Step 4: Configure Web App
1. Go to "Web" tab
2. Click "Add a new web app"
3. Choose "Manual configuration"
4. Choose Python 3.10
5. Set source code: `/home/yourusername/project/backend`
6. Set WSGI file to point to your Flask app

### Step 5: Set Environment Variables
In WSGI configuration file, add:
```python
os.environ['MONGO_URI_ATLAS'] = 'your-connection-string'
os.environ['MONGODB_DB_NAME'] = 'bloodsmear'
```

---

## 📝 Important Configuration Changes

### 1. Update CORS for Production

In `backend/app.py`, update CORS:
```python
CORS(app, origins=[
    "https://your-frontend-domain.com",
    "http://localhost:5001"  # Keep for local testing
])
```

### 2. Update MongoDB Connection

Your `.env` already has Atlas configured:
```env
MONGO_URI_ATLAS=mongodb+srv://bhanuprakash14ai_db_user:yZIE98nrgiCoYodr@bloodsmearcluster.kozntar.mongodb.net/bloodsmear?retryWrites=true&w=majority
```

### 3. Update Frontend API URLs

In your JavaScript files, update API base URL:
```javascript
const API_BASE_URL = 'https://your-backend-url.com/api';
```

---

## 🔐 Security for Production

### 1. Environment Variables
Never commit `.env` file! Use platform's environment variable settings.

### 2. Update MongoDB Network Access
In MongoDB Atlas:
- Go to Network Access
- Add `0.0.0.0/0` (allow from anywhere)
- Or add your deployment platform's IP addresses

### 3. Add Secret Key
In `app.py`, add:
```python
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your-secret-key-here')
```

---

## 📊 Model Deployment Considerations

Your model file (`best_model.pth`) is likely large. Options:

### Option A: Include in Repository
- ✅ Simple
- ⚠️ Large repo size
- ⚠️ Slow deployments

### Option B: Cloud Storage
- ✅ Faster deployments
- ✅ Smaller repo
- Store model in AWS S3, Google Cloud Storage, or similar
- Download on startup

### Option C: Model Optimization
- Reduce model size with quantization
- Use ONNX for faster inference

---

## 🧪 Testing Deployment

After deployment, test these endpoints:

```bash
# Health check
curl https://your-app-url.com/api/health

# Register
curl -X POST https://your-app-url.com/api/register \
  -H "Content-Type: application/json" \
  -d '{"name":"Test","email":"test@test.com","password":"test123"}'

# Login
curl -X POST https://your-app-url.com/api/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@test.com","password":"test123"}'
```

---

## 📈 Monitoring

### Render:
- View logs in dashboard
- Monitor resource usage
- Set up alerts

### Railway:
- Real-time logs
- Metrics dashboard
- Usage tracking

---

## 🐛 Common Deployment Issues

### Issue 1: Module Not Found
**Solution:** Ensure all dependencies in `requirements.txt`

### Issue 2: MongoDB Connection Timeout
**Solution:** 
- Check MongoDB Atlas network access
- Verify connection string
- Add `0.0.0.0/0` to IP whitelist

### Issue 3: Model Loading Error
**Solution:**
- Ensure model file is included
- Check file path is correct
- Verify sufficient memory

### Issue 4: CORS Errors
**Solution:**
- Update CORS configuration
- Add frontend domain to allowed origins

---

## 🚀 Quick Start: Deploy to Render Now

1. **Push to GitHub:**
```bash
cd bloodsmearimageanalysisproject/project
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/yourusername/blood-smear-analysis.git
git push -u origin main
```

2. **Go to Render.com**
3. **New Web Service** → Connect GitHub
4. **Configure as shown in Option 1**
5. **Deploy!**

---

## 📞 Need Help?

- Render Docs: https://render.com/docs
- Railway Docs: https://docs.railway.app/
- Vercel Docs: https://vercel.com/docs
- PythonAnywhere: https://help.pythonanywhere.com/

---

## ✅ Post-Deployment

After successful deployment:
- [ ] Test all features
- [ ] Update frontend with production API URL
- [ ] Monitor logs for errors
- [ ] Set up custom domain (optional)
- [ ] Enable HTTPS (automatic on most platforms)
- [ ] Share your deployed app!

Your MongoDB Atlas is already configured and ready for production! 🎉
