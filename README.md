# CareerForge AI Resume & Career Coach

## Overview

CareerForge is an AI-powered Resume & Career Coach that analyzes PDF resumes using an LLM and provides structured feedback including:

- Resume Score
- Strengths
- Weaknesses
- Missing Skills
- Career Suggestions

The application stores resume information and AI analysis in PostgreSQL using FastAPI and SQLAlchemy.

---

## Features

- Upload Resume (PDF)
- Extract Text from PDF
- AI Resume Analysis
- Resume Score (0–100)
- Strengths & Weaknesses
- Missing Skills Detection
- Career Suggestions
- PostgreSQL Database Integration
- REST API with FastAPI

---

## Tech Stack

### Backend

- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic

### AI

- Groq API
- Llama 3.3 70B

### Libraries

- PyMuPDF
- python-dotenv

---

## Project Structure

```
CareerForgeAPI
│
├── routers/
├── services/
├── uploads/
├── crud.py
├── database.py
├── models.py
├── schemas.py
├── main.py
└── requirements.txt
```

---

## API Workflow

1. User uploads PDF resume
2. Resume is stored
3. PDF text is extracted
4. AI analyzes the resume
5. Resume metadata is stored
6. AI analysis is stored
7. JSON response is returned

---

## API Endpoint

### Upload Resume

```
POST /upload/
```

Accepts:

- PDF File

Returns:

- Resume Score
- Strengths
- Weaknesses
- Missing Skills
- Career Suggestions

---

## Database Tables

- Users
- Resumes
- Resume Analysis
- Skills
- Resume Skills
- Career Paths
- Resume Versions
- User Goals

(Current MVP uses the core tables. Remaining tables are reserved for future features.)

---

## Future Enhancements

- User Authentication
- Resume Versioning
- Skill Tracking
- Personalized Career Roadmaps
- Frontend Dashboard
- Resume Comparison

---

## Author

Medha D

First Year Computer Science Engineering