# Deployment Guide

## 🚀 Part 1: Push to GitHub Safely

### Step 1: Verify .env is Excluded

```bash
# Check if .env is in .gitignore
cat .gitignore | findstr .env

# Verify .env won't be committed
git status
# .env should NOT appear in the list
```

### Step 2: Initialize Git Repository

```bash
cd "C:\Users\ammar\Downloads\Hack 1"
git init
git add .
git commit -m "Initial commit: Docusaurus with RAG chatbot"
```

### Step 3: Create GitHub Repository

1. Go to https://github.com/new
2. Create a new repository (e.g., `cyberattacks-history-rag`)
3. **DO NOT** initialize with README (you already have one)

### Step 4: Push to GitHub

```bash
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git
git branch -M main
git push -u origin main
```

### Step 5: Double-Check Security

1. Visit your GitHub repo
2. Verify `.env` is **NOT** visible
3. Verify `.env.example` **IS** visible
4. If you see `.env`, immediately:
   ```bash
   git rm --cached .env
   git commit -m "Remove .env from tracking"
   git push
   ```
5. Rotate all API keys in Qdrant dashboard

---

## 🌐 Part 2: Deploy Frontend to Vercel

### Vercel Will Deploy:
✅ Docusaurus static site (docs + chat page)  
✅ ChatWidget component  
❌ Backend API (needs separate deployment)

### Step 1: Import to Vercel

1. Go to https://vercel.com/new
2. Import your GitHub repository
3. Configure build settings:
   - **Framework Preset**: Docusaurus
   - **Root Directory**: `docu-youtube`
   - **Build Command**: `npm run build`
   - **Output Directory**: `build`

### Step 2: Add Environment Variables (OPTIONAL)

In Vercel dashboard → Settings → Environment Variables:
- `BASE_URL` = `https://your-site.vercel.app/docs`

(Other vars not needed for static build)

### Step 3: Deploy

Click "Deploy" - Vercel will build and deploy your Docusaurus site.

### ⚠️ Important: Backend Not Deployed

The RAG chatbot **will not work** on Vercel yet because the backend (FastAPI) is not deployed. Users will see "Failed to fetch" errors.

---

## 🔧 Part 3: Deploy Backend

### Option A: Convert to Vercel Serverless Functions (Recommended for Vercel)

**Pros**: Same domain, no CORS issues  
**Cons**: Cold starts, limited execution time

1. Create `api/search.py`:

```python
from fastapi import FastAPI, Request
from mangum import Mangum
# ... import your existing api.py code ...

app = FastAPI()
# ... your existing FastAPI code ...

handler = Mangum(app)
```

2. Update `vercel.json`:

```json
{
  "builds": [
    { "src": "docu-youtube/package.json", "use": "@vercel/static-build" },
    { "src": "api/*.py", "use": "@vercel/python" }
  ],
  "routes": [
    { "src": "/api/(.*)", "dest": "api/$1" },
    { "handle": "filesystem" },
    { "src": "/(.*)", "dest": "/docu-youtube/$1" }
  ]
}
```

3. Update frontend to use `/api/search` instead of `http://localhost:8000/search`

### Option B: Deploy Backend to Railway (Easiest)

**Pros**: Free tier, easy setup, always-on  
**Cons**: Different domain (CORS needed)

1. Go to https://railway.app
2. "New Project" → "Deploy from GitHub repo"
3. Select your repo
4. Railway auto-detects Python
5. Add environment variables in Railway dashboard:
   - `QDRANT_URL`
   - `QDRANT_API_KEY`
   - `QDRANT_COLLECTION_NAME`
6. Railway will give you a URL like `https://your-app.up.railway.app`
7. Update frontend `BACKEND_URL`:

```javascript
// In ChatWidget.js and chat.js
const BACKEND_URL = 'https://your-app.up.railway.app/search';
```

8. Update backend CORS in `api.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://your-vercel-app.vercel.app"],  # Your Vercel URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Option C: Deploy to Render

Similar to Railway:
1. Go to https://render.com
2. "New Web Service"
3. Connect GitHub repo
4. Root directory: `backend`
5. Build command: `pip install -r requirements.txt`
6. Start command: `uvicorn api:app --host 0.0.0.0 --port $PORT`
7. Add environment variables
8. Deploy

---

## 📋 Post-Deployment Checklist

- [ ] Frontend deployed and accessible
- [ ] Backend deployed and accessible
- [ ] Frontend points to correct backend URL
- [ ] CORS configured correctly
- [ ] Environment variables set in both platforms
- [ ] Test RAG chatbot on production
- [ ] `.env` confirmed NOT in GitHub
- [ ] Documentation ingested to Qdrant Cloud

---

## 🔍 Testing Production Deployment

1. Visit your Vercel site
2. Click the 💬 chat button
3. Ask: "What is ransomware?"
4. Should see answer with sources
5. If "Failed to fetch":
   - Check browser console for CORS errors
   - Verify backend URL is correct
   - Verify backend is running

---

## 🆘 Troubleshooting

### "Failed to fetch" on production
- Backend not deployed or URL incorrect
- CORS not configured for your Vercel domain

### Build fails on Vercel
- Check build logs
- Ensure `docu-youtube` is set as root directory
- Verify `package.json` has correct scripts

### Backend 500 errors
- Check backend logs
- Verify environment variables are set
- Check Qdrant collection exists and has data

---

## 🎉 Success!

Your site is live with:
- ✅ Professional documentation
- ✅ RAG-powered chatbot
- ✅ Semantic search
- ✅ 100% free infrastructure

Share your URL and get those bonus points! 🏆
