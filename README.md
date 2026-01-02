# Cyberattacks in History - RAG-Enabled Documentation

A professional documentation site powered by Docusaurus with an integrated RAG (Retrieval-Augmented Generation) chatbot for intelligent Q&A about cyber attacks throughout history.

## 🌟 Features

- **📚 Interactive Documentation** - Professional book-style presentation of cyber attack history
- **🤖 RAG Chatbot** - Ask questions and get answers from the documentation using semantic search
- **🔍 Vector Search** - Powered by Qdrant Cloud for fast, accurate retrieval
- **🆓 100% Free** - Uses local embeddings (sentence-transformers) - no paid APIs required
- **💬 Floating Chat Widget** - Available on every page for instant access

## 🏗️ Architecture

```
Frontend (Docusaurus)  →  Backend (FastAPI)  →  Vector DB (Qdrant Cloud)
     localhost:3000          localhost:8000         Cloud-hosted
```

- **Frontend**: Docusaurus React app with chat interface
- **Backend**: Python FastAPI server for embeddings and search
- **Vector DB**: Qdrant Cloud (free tier) for vector storage
- **Embeddings**: Local sentence-transformers (all-MiniLM-L6-v2)

## 🚀 Quick Start

### Prerequisites

- Node.js 18+ and npm
- Python 3.9+
- Qdrant Cloud account (free tier)

### 1. Clone and Setup

```bash
git clone <your-repo-url>
cd "Hack 1"
```

### 2. Configure Environment Variables

Copy `.env.example` to `.env` and fill in your credentials:

```bash
cp .env.example .env
```

Edit `.env` with your Qdrant credentials:
- `QDRANT_URL` - From Qdrant Cloud dashboard
- `QDRANT_API_KEY` - From Qdrant Cloud dashboard
- `BASE_URL` - Your Docusaurus site URL

### 3. Backend Setup

```bash
cd backend
python -m pip install -r requirements.txt
```

Create `requirements.txt`:
```
fastapi
uvicorn
python-dotenv
sentence-transformers
torch
httpx
qdrant-client
beautifulsoup4
lxml
pydantic
loguru
```

### 4. Ingest Documentation

Run once to populate the vector database:

```bash
python main.py
```

This will:
- Crawl your Docusaurus site
- Generate embeddings using local models
- Store vectors in Qdrant Cloud

### 5. Start Backend API

```bash
python api.py
```

Backend runs on `http://localhost:8000`

### 6. Start Frontend

```bash
cd ../docu-youtube
npm install
npm run start
```

Frontend runs on `http://localhost:3000`

## 📦 Deployment

### Vercel (Frontend Only)

Vercel will automatically deploy your Docusaurus site:

1. Push code to GitHub
2. Import project in Vercel
3. Add environment variables in Vercel dashboard:
   - `BASE_URL`
   - (Other vars not needed for static build)

**⚠️ Note**: Vercel only hosts the static frontend. You need to deploy the backend separately.

### Backend Deployment Options

**Option 1: Vercel Serverless Functions** (Recommended)
- Convert `backend/api.py` to Vercel serverless functions
- Place in `api/` directory
- Update `vercel.json` with Python runtime

**Option 2: Railway/Render/Fly.io**
- Deploy FastAPI backend to Railway (free tier)
- Update frontend `BACKEND_URL` to point to deployed backend

**Option 3: Docker + Cloud Run**
- Containerize backend
- Deploy to Google Cloud Run (free tier)

### Environment Variables for Production

In Vercel dashboard, add:
- `QDRANT_URL`
- `QDRANT_API_KEY`
- `QDRANT_COLLECTION_NAME`

In backend hosting platform, add all `.env` variables.

## 🛠️ Project Structure

```
Hack 1/
├── backend/
│   ├── api.py              # FastAPI server (search endpoint)
│   ├── main.py             # Ingestion pipeline
│   └── pyproject.toml
├── docu-youtube/
│   ├── docs/               # Documentation markdown files
│   ├── src/
│   │   ├── components/
│   │   │   ├── ChatWidget.js
│   │   │   └── ChatWidget.css
│   │   ├── pages/
│   │   │   └── chat.js
│   │   └── theme/
│   │       └── Root.js     # Injects ChatWidget globally
│   ├── docusaurus.config.ts
│   └── package.json
├── .env                    # Environment variables (NEVER commit)
├── .env.example            # Template for .env
└── .gitignore
```

## 🔐 Security

**CRITICAL**: Never commit `.env` to GitHub!

- `.gitignore` is configured to exclude `.env`
- Use `.env.example` as a template
- Add secrets to Vercel/hosting platform dashboard
- Rotate API keys if accidentally exposed

## 📝 Usage

### RAG Chatbot

1. Click the floating 💬 button (bottom-right on any page)
2. Ask questions like:
   - "What is ransomware?"
   - "Tell me about Stuxnet"
   - "What were the major data breaches?"
3. Get answers with source citations

### Adding Content

1. Add/edit markdown files in `docu-youtube/docs/`
2. Re-run ingestion: `python backend/main.py`
3. Restart backend: `python backend/api.py`

## 🎯 Bonus Features (To Be Added)

- [ ] **Authentication** - better-auth signup/signin
- [ ] **User Profiles** - Collect software/hardware background
- [ ] **Personalization** - Adjust content based on user profile
- [ ] **Translation** - Urdu translation button per chapter

## 📄 License

MIT

## 🤝 Contributing

Pull requests welcome!

## 📧 Contact

[Your contact info]
