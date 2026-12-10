# 🎓 AI-Powered Student Placement Management Portal

A full-stack web application that streamlines campus placements for **students**, **recruiters**,
and the **placement office (admin)**, with AI/NLP features for resume parsing, resume screening,
job recommendations, and a preliminary AI interview chatbot — all running fully offline using
classical NLP (TF-IDF + cosine similarity + rule-based logic), so no external API keys are required.

---

## Features

- **Student**: profile management, resume upload & AI parsing, AI resume analysis/screening,
  job search, AI-powered job recommendations, eligibility checking, applications tracking,
  interview schedule, AI preliminary interview with instant feedback, placement status, notifications.
- **Recruiter**: company profile, job posting (pending admin approval), applicant tracking,
  AI-assisted resume screening, candidate shortlisting/rejection, interview scheduling, final
  selection & placement recording.
- **Admin / Placement Officer**: approve companies & jobs, verify students, manage applications,
  interviews and placements, generate filtered reports, and view analytics dashboards (charts).
- **AI/NLP**: PDF resume parsing (pdfplumber + regex/keyword extraction), TF-IDF & cosine-similarity
  based resume screening and job recommendation, rule-based eligibility checks, and a rule/NLP-based
  AI interview evaluator (technical + HR questions with technical/communication/relevance scoring).
- **Security**: JWT auth, bcrypt password hashing, role-based authorization, input validation,
  secure PDF-only uploads with size limits, environment-variable based secrets.

> **Important**: AI resume screening and the AI interview are **assistive tools only**. They never
> make autonomous hiring decisions — a human recruiter or the placement office always makes the
> final call.

---

## Technology Stack

| Layer      | Technology |
|------------|------------|
| Frontend   | React.js (Vite), Bootstrap 5, Axios, React Router, Chart.js, React Icons |
| Backend    | Python 3, Flask, Flask-CORS, Flask-JWT-Extended, PyMongo, bcrypt |
| Database   | MongoDB (local or Atlas) |
| AI/NLP     | scikit-learn (TF-IDF, cosine similarity), pdfplumber |
| Auth       | JWT + bcrypt + role-based authorization |
| Testing    | pytest + mongomock (in-memory MongoDB, no server required for tests) |

---

## System Architecture

```
React (Vite)  →  Axios  →  Flask REST API  →  Services / AI Layer  →  MongoDB
```

- **routes/** — thin HTTP layer: validates input, calls services, returns JSON.
- **services/** — all business & AI logic (resume parsing, screening, recommendations,
  eligibility, interview AI, notifications), kept separate from routes.
- **middleware/** — JWT role-based access control decorators.
- **db.py** — single MongoDB connection + collection handles + indexes.

---

## Folder Structure

```
ai-placement-portal/
├── backend/
│   ├── app.py, config.py, db.py, seed.py, requirements.txt, .env.example
│   ├── routes/        # 11 blueprints (auth, students, companies, jobs, applications,
│   │                    resume, interviews, placements, notifications, ai, admin)
│   ├── services/       # resume_parser, resume_screening, job_recommendation,
│   │                    eligibility_service, interview_ai, notification_service
│   ├── middleware/      # auth_middleware.py (role_required decorator)
│   ├── utils/          # validators.py, helpers.py
│   ├── tests/          # pytest suite (mongomock-backed, no real DB needed)
│   └── uploads/resumes/ # uploaded PDF resumes are stored here
└── frontend/
    ├── package.json, vite.config.js, index.html
    └── src/
        ├── components/, context/, services/, layouts/
        └── pages/{auth,student,recruiter,admin}/
```

---

## MongoDB Setup

**Option A — Local MongoDB**
1. Install MongoDB Community Edition and start it: `mongod`
2. Use the default connection string in `.env`: `mongodb://localhost:27017/ai_placement_portal`

**Option B — MongoDB Atlas (cloud)**
1. Create a free cluster at [mongodb.com/cloud/atlas](https://www.mongodb.com/cloud/atlas)
2. Get your connection string and put it in `.env` as `MONGO_URI`

No manual collection creation is needed — MongoDB creates collections automatically on first
insert, and `db.py` creates required indexes at startup.

---

## Backend Installation & Setup

```bash
cd backend
python -m venv venv
```

Activate the virtual environment:

```bash
# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure environment variables:

```bash
cp .env.example .env
# then edit .env and set MONGO_URI, JWT_SECRET, etc.
```

Seed the database with realistic demo data (**this clears existing data**):

```bash
python seed.py
```

Run the backend server:

```bash
python app.py
```

The API will be available at `http://localhost:5000`. Health check: `GET /api/health`.

### Run backend tests

```bash
pytest tests/ -v
```

Tests run against an in-memory MongoDB (`mongomock`), so no real database connection is needed.

---

## Frontend Installation & Setup

```bash
cd frontend
npm install
npm run dev
```

The app will be available at `http://localhost:5173`. Vite is pre-configured to proxy `/api`
requests to `http://localhost:5000` (see `vite.config.js`), so no CORS configuration is needed
in development beyond what's already set in the Flask backend.

To build for production:

```bash
npm run build
npm run preview
```

---

## Demo Accounts (after running `seed.py`)

| Role      | Email                        | Password       |
|-----------|-------------------------------|----------------|
| Admin     | admin@campus.edu              | Admin@123      |
| Student   | aarav.sharma@student.edu      | Student@123    |
| Student   | diya.patel@student.edu        | Student@123    |
| Recruiter | hr@technova.com               | Recruiter@123  |
| Recruiter | hr@datapeak.com               | Recruiter@123  |
| Recruiter | hr@finedge.com                | Recruiter@123  |

(All seeded students share the password `Student@123`; all seeded recruiters share
`Recruiter@123`.)

---

## Notifications (Email/SMS)

Email and SMS notifications run in **mock mode** by default (logged to the backend console and
still recorded in-app) if `EMAIL_API_KEY` / `SMS_API_KEY` are left blank in `.env`. This lets the
whole notification flow work end-to-end without any paid third-party account. To enable real
sending, plug your provider's SDK into `services/notification_service.py` at the marked
integration points and set the corresponding API key in `.env`.

---

## API Overview

All endpoints are prefixed with `/api`. See `backend/routes/` for the full list; highlights:

- `POST /auth/register`, `POST /auth/login`, `GET /auth/me`
- `GET/PUT /students/me`, `GET/PUT /students/<id>`
- `GET/POST/PUT/DELETE /jobs`, `POST /jobs/<id>/check-eligibility`, `GET /jobs/mine`
- `POST /applications`, `GET /applications/student/<id>`, `PUT /applications/<id>/status`
- `POST /resume/upload`, `POST /resume/analyze`, `PUT /resume/<id>`
- `POST /ai/resume-screen`, `GET /ai/job-recommendations/<student_id>`
- `POST /ai/interview/start|answer|evaluate`, `GET /ai/interview/<student_id>`
- `POST /interviews`, `PUT /interviews/<id>`
- `POST /placements`, `GET /placements`
- `GET /admin/dashboard`, `GET /admin/analytics`, `GET /admin/reports/<type>`

All responses follow a consistent shape:

```json
{ "success": true, "message": "...", "data": { ... } }
{ "success": false, "message": "..." }
```

---

## Notes for Reviewers / Viva

- AI features are implemented with genuine NLP/ML techniques (TF-IDF vectorization, cosine
  similarity, keyword-based extraction) rather than hardcoded values — see `backend/services/`.
- Role-based access control is enforced server-side via `middleware/auth_middleware.py`, not just
  hidden in the UI.
- Company and job postings require admin approval before becoming visible to students, modeling a
  realistic placement-office workflow.
- The full backend test suite (`pytest tests/`) passes against an isolated in-memory database,
  demonstrating the API layer, eligibility engine, and AI services all work correctly end-to-end.
