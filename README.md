# 🎯 AI Job Hunter

> **AI-powered job search & matching platform** — Find your perfect job based on your skills, experience, and preferences. All applications are submitted manually by the user.

---

## Features

- 🤖 **AI Job Matching** — LLM-powered analysis scoring jobs against your profile
- 📄 **Resume Parsing** — Upload PDF/DOCX; AI extracts skills, education, experience
- 🔍 **Multi-Source Job Search** — Modular adapter architecture (Adzuna, Remotive, etc.)
- 🔔 **Email Notifications** — Alerts when high-match jobs are found
- ⏰ **Scheduled Searches** — Daily, 12h, or weekly automatic job hunting
- 🔒 **Privacy-first** — You control where and when you apply

---

## Getting Started

### 1. Clone the repository
```bash
git clone <repo-url>
cd ai-job-hunter
```

### 2. Create a virtual environment
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment
```bash
cp .env.example .env
# Edit .env and fill in your API keys and secrets
```

### 5. Run the application
```bash
python app.py
```

Visit `http://127.0.0.1:5000` in your browser.

---

## Environment Variables

See [`.env.example`](.env.example) for all required variables.

| Variable | Description |
|---|---|
| `SECRET_KEY` | Flask session secret (use a long random string) |
| `DATABASE_URL` | SQLite path (default) or PostgreSQL URL |
| `OPENAI_API_KEY` | OpenAI API key for AI analysis |
| `GEMINI_API_KEY` | Google Gemini API key (alternative to OpenAI) |
| `ADZUNA_APP_ID` / `ADZUNA_APP_KEY` | Adzuna job API credentials |
| `MAIL_*` | SMTP email settings for notifications |

---

## Project Structure

```
ai-job-hunter/
├── app.py              # Flask app factory
├── config.py           # Configuration classes
├── requirements.txt    # Python dependencies
├── .env.example        # Env var template
├── routes/             # Flask blueprints
├── agents/             # AI agents (resume, matching)
├── services/
│   └── job_sources/    # Job source adapters
├── models/             # SQLAlchemy models
├── utils/              # Shared utilities
├── templates/          # Jinja2 HTML templates
├── static/             # CSS, JS, images
├── uploads/            # User resume uploads (gitignored)
├── database/           # SQLite database (gitignored)
├── tests/              # Unit tests
└── data/               # Static data files
```

---

## Build Phases

| Phase | Status | Description |
|---|---|---|
| 1 | ✅ Complete | Flask skeleton + CSS design system + Dashboard |
| 2 | 🔜 Next | Authentication + User profile |
| 3 | ⏳ Planned | Resume upload + AI parsing |
| 4 | ⏳ Planned | Job source adapters |
| 5 | ⏳ Planned | AI job analysis + scoring |
| 6 | ⏳ Planned | Match ranking + deduplication |
| 7 | ⏳ Planned | Email notifications |
| 8 | ⏳ Planned | APScheduler automatic searches |
| 9 | ⏳ Planned | Testing + security hardening |

---

## Security

- Passwords hashed with Werkzeug (bcrypt)
- CSRF protection on all forms
- File uploads validated (type + size)
- All secrets in environment variables — never committed
- Safe SQLAlchemy ORM queries

---

## License

MIT
