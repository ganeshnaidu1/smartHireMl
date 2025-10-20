# 🧠 SmartHireML
**AI-Powered Resume Matcher That Reinvents Hiring**

[![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.119.0-green.svg)](https://fastapi.tiangolo.com/)
[![Azure OpenAI](https://img.shields.io/badge/Azure-OpenAI-orange.svg)](https://azure.microsoft.com/en-us/products/ai-services/openai-service)

---

## 🚀 Overview

SmartHireML is an intelligent resume-job matching engine that replaces outdated keyword-based ATS systems. 

**The Problem:** Traditional ATS can be easily gamed with keyword stuffing. Anyone can ask ChatGPT to generate an "ATS-friendly" resume.

**The Solution:** Use AI to understand semantic meaning, transferable skills, and real experience fit — not just keyword frequency.

---

## ✨ Key Features

- 🤖 **AI-Powered Resume Parsing** - Automatically extracts name, email, phone, skills, and experience from PDF resumes
- 🎯 **Semantic Matching** - Uses Azure OpenAI (GPT-4o-mini) to understand context, not just keywords
- 📊 **Smart Scoring** - Returns match percentage (0-100%) based on skill overlap and experience relevance
- 💾 **JSON Persistence** - No database required - saves to local JSON files
- 🎨 **Clean UI** - Simple, responsive interface for candidates and recruiters
- ⚡ **Real-Time Results** - Get top 10 matching candidates instantly

---

## ⚙️ Tech Stack

| Component | Technology |
|-----------|------------|
| **Backend** | FastAPI |
| **AI/ML** | Azure OpenAI (GPT-4o-mini) |
| **PDF Parsing** | PyMuPDF |
| **Storage** | JSON (local files) |
| **Frontend** | Vanilla JavaScript + HTML/CSS |

---

## 🚀 Quick Start

### Prerequisites

- Python 3.12+
- Azure OpenAI API key and endpoint

### Installation

1. **Install dependencies**
```bash
pip install -r requirements.txt
```

2. **Configure Azure OpenAI**

Create a `.env` file in the root directory:

```env
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_KEY=your-api-key-here
AZURE_OPENAI_DEPLOYMENT=your-deployment-name
AZURE_OPENAI_API_VERSION=2024-12-01-preview
```

3. **Run the application**
```bash
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

4. **Open your browser**
Navigate to: **http://127.0.0.1:8000/**

---

## 📖 How It Works

### For Candidates 👤

1. Go to http://127.0.0.1:8000/
2. Click **"I'm a Candidate"**
3. Upload your PDF resume
4. AI extracts your name, email, skills, and experience
5. Done! You're in the system

### For Recruiters 💼

1. Go to http://127.0.0.1:8000/
2. Click **"I'm a Recruiter"**
3. Enter job title, description, and required skills
4. Click **"Find Matching Candidates"**
5. Get top 10 matches with match percentage, name, email, and skills

---

## 🔄 Matching Algorithm

### Traditional ATS (Keyword-Based)
```
Score = (Keywords in Resume) / (Total Keywords) × 100
```
**Problem:** Easily gamed with keyword stuffing

### SmartHireML (AI-Powered)
```python
# GPT-4o-mini analyzes:
- Semantic skill overlap (Python vs. programming languages)
- Experience relevance (5 years backend vs. 2 years frontend)
- Job requirement fit (senior role vs. junior candidate)
- Transferable skills (leadership, problem-solving)

Score = AI-generated match percentage (0-100%)
```
**Benefit:** Understands context, not just word frequency

---

## 📊 API Endpoints

### Candidates
- `POST /api/v1/upload/` - Upload PDF resume
- `POST /api/v1/candidates/` - Add candidate manually
- `GET /api/v1/candidates/` - List all candidates

### Jobs
- `POST /api/v1/jobs/` - Create job posting
- `GET /api/v1/jobs/` - List all jobs

### Matching
- `GET /api/v1/matches/{job_id}?top_k=10` - Get top N matching candidates

### Interactive Docs
- `GET /docs` - Swagger UI

---

## 🏗️ Project Structure

```
SmartHireML/
├── main.py                 # FastAPI application
├── .env                    # Azure OpenAI credentials
├── requirements.txt        # Dependencies
├── data/                   # JSON storage (auto-created)
├── static/                 # Frontend HTML/CSS/JS
├── api/v1/
│   ├── endpoints/          # API routes
│   └── schemas/            # Pydantic models
└── services/
    ├── ai_service.py       # Azure OpenAI integration
    ├── parser.py           # PDF extraction
    └── matcher.py          # Matching logic
```

---

## 💡 Why I Built This

Traditional ATS systems are broken in the age of LLMs. When anyone can generate a "perfect" ATS resume with ChatGPT, keyword matching becomes meaningless.

**The future of hiring is semantic understanding, not keyword counting.**

This project proves that intelligent hiring tools can understand context, not just keywords.

---

## 🚧 Future Enhancements

- [ ] Email notifications when matched to jobs
- [ ] Embeddings-based vector search with PostgreSQL
- [ ] Multi-format support (DOCX, TXT)
- [ ] Authentication & authorization
- [ ] Deployment guide (Docker, AWS, Azure)

---

*"Hire for skills, not keywords."*
