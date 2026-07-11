# SHL AI Assessment Recommender

**Conversational AI-powered Assessment Recommendation System**

A FastAPI-based intelligent recommendation system that helps recruiters identify suitable SHL assessments based on hiring requirements. The application supports conversational interactions, asks clarifying questions, recommends relevant assessments from the SHL catalog, and exposes production-ready REST APIs.

---

## 🌟 Features

### 🤖 Conversational AI
- Multi-turn conversation support
- Clarification for vague hiring requirements
- Context-aware recommendations
- Structured JSON API responses

### 🔍 Smart Assessment Retrieval
- Searches the SHL assessment catalog
- Keyword-based relevance ranking
- Returns top matching assessments
- Supports technical and non-technical roles

### ⚡ REST API
- FastAPI backend
- OpenAPI (Swagger) documentation
- Health monitoring endpoint
- JSON request/response interface

### ☁️ Deployment
- Deployed on Render
- Public API endpoints
- Interactive Swagger documentation

---

# 🚀 Live Demo

### Live API

https://shl-ai-agent-r0as.onrender.com

### Swagger Documentation

https://shl-ai-agent-r0as.onrender.com/docs

### Health Check

https://shl-ai-agent-r0as.onrender.com/health

---

# 📷 API Preview

### POST /chat

Example Request

```json
{
  "messages": [
    {
      "role": "user",
      "content": "Hiring a Java developer"
    }
  ]
}
```

Example Response

```json
{
  "reply": "I found 10 matching SHL assessments.",
  "recommendations": [
    {
      "name": "Java 8 (New)",
      "url": "...",
      "test_type": "Knowledge & Skills"
    }
  ],
  "end_of_conversation": true
}
```

---

# 🎯 Features Supported

✅ Assessment Recommendation

✅ Clarification Questions

✅ Conversation Refinement

✅ Assessment Comparison

✅ Health Monitoring

✅ REST API

✅ Swagger Documentation

---

# 🛠️ Technology Stack

## Backend

- Python
- FastAPI
- Uvicorn

## Data

- JSON
- SHL Assessment Catalog

## Libraries

- Requests
- BeautifulSoup
- Pydantic

## Deployment

- Render

## Version Control

- Git
- GitHub

---

# 📁 Project Structure

```
SHL-AI-Agent
│
├── app
│   ├── main.py
│   ├── brain.py
│   ├── search.py
│   └── models.py
│
├── catalog
│   └── shl_catalog.json
│
├── scripts
│   └── scrape_catalog.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/Archieagarwal37/SHL-AI-Agent.git
```

Go to project directory

```bash
cd SHL-AI-Agent
```

Create virtual environment

```bash
python -m venv venv
```

Activate

macOS/Linux

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the server

```bash
uvicorn app.main:app --reload
```

Open

```
http://127.0.0.1:8000/docs
```

---

# 🧠 Recommendation Pipeline

```
User Query
      │
      ▼
Conversation Processing
      │
      ▼
Role & Skill Extraction
      │
      ▼
Search SHL Catalog
      │
      ▼
Keyword Matching
      │
      ▼
Rank Assessments
      │
      ▼
Return Top Recommendations
```

---

# 👨‍💻 My Contribution

Designed and developed the complete backend system.

Implemented:

- FastAPI REST API
- Conversational recommendation engine
- Assessment retrieval module
- Search and ranking logic
- Multi-turn conversation flow
- API deployment on Render
- GitHub project management

---

# 🔍 API Endpoints

## GET /

Returns welcome message.

---

## GET /health

Checks server status.

Example

```json
{
    "status":"ok"
}
```

---

## POST /chat

Accepts user hiring requirements and returns recommended SHL assessments.

---

## 📊 Evaluation

The system was evaluated through multiple conversational scenarios including:

- Java Developer
- Python Developer
- Backend Engineer
- Software Engineer
- AI Engineer
- Vague hiring requests
- Conversation refinement
- Assessment comparison

Evaluation focused on:

- Recommendation relevance
- Response correctness
- API validation
- Conversation handling

---

# 🚀 Future Improvements

- Semantic Search using Embeddings
- Vector Database Integration
- LLM-powered Ranking
- Hybrid Search (BM25 + Embeddings)
- Personalized Recommendations
- Advanced Assessment Comparison
- Authentication & User Profiles

---

# 📈 Highlights

✅ FastAPI Backend

✅ RESTful APIs

✅ Render Deployment

✅ OpenAPI Documentation

✅ GitHub Version Control

✅ Production Ready

---

# 📄 License

This project was developed for educational purposes as part of the SHL AI Assessment Recommender assignment.

---

# 👨‍💻 Author

**Archie Agarwal**

Software Engineer Intern @ BlackSoil Capital

LinkedIn

https://www.linkedin.com/in/archie-agarwal-b45993272/

GitHub

https://github.com/Archieagarwal37

---

⭐ If you found this project useful, consider giving it a star!
