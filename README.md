# ⚡ StudyAI – AI-Powered Study Platform

> A lightweight, full-stack AI study assistant built with Flask, MySQL, and the OpenAI API. Upload your notes, get instant summaries, generate quizzes, and chat with an AI that knows your material.

---

## Features

- **Smart Notes Upload** – Upload PDF or TXT files; text is extracted and stored automatically
- **AI Summarization** – Generate quick bullet-point or detailed structured summaries
- **Quiz Generator** – Convert notes into MCQ, short-answer, or mixed quizzes
- **Study Chatbot** – Context-aware Q&A grounded in your own notes
- **Dashboard** – Overview of notes, quizzes, and recent conversations

---

## Project Structure

```
project-root/
│── app/
│   │── __init__.py           # App factory & extension setup
│   │── auth.py               # Flask-Login user loader
│   │── constants.py          # App-wide constants
│   │── helpers.py            # File utilities
│   │── ai_service.py         # OpenAI API calls
│   ├── controllers/
│   │     ├── main_controller.py   # Auth & notes business logic
│   │     └── ai_controller.py     # AI feature logic
│   ├── models/
│   │     ├── user_model.py
│   │     ├── notes_model.py
│   │     └── quiz_model.py        # Quiz + ChatHistory
│   ├── routes/
│   │     ├── main_routes.py       # Auth, dashboard, notes
│   │     └── ai_routes.py         # Summarize, quiz, chat endpoints
│   ├── services/
│   │     ├── file_processor.py    # PDF / TXT extraction
│   │     ├── summarizer.py
│   │     └── quiz_generator.py
│   ├── static/
│   │     ├── css/style.css
│   │     └── js/app.js
│   └── templates/               # All Jinja2 HTML templates
│── config.py
│── .env
│── .gitignore
│── requirements.txt
│── run.py
│── migration_full.sql
└── README.md
```

---

## Setup Instructions

### 1. Clone and create virtual environment

```bash
git clone https://github.com/yourusername/studyai.git
cd studyai
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure environment variables

Copy `.env` and fill in your values:

```bash
cp .env .env.local   # or edit .env directly
```

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=ai_study_assistant
SECRET_KEY=change-this-to-a-long-random-string
OPENAI_API_KEY=sk-...your-key-here...
FLASK_ENV=development
```

### 3. Add your OpenAI API Key

1. Go to https://platform.openai.com/api-keys
2. Create a new secret key
3. Paste it as `OPENAI_API_KEY` in your `.env` file

---

## MySQL Workbench Setup

1. Open **MySQL Workbench** and connect to your local instance
2. Open a new SQL tab: **File → New Query Tab**
3. Open `migration_full.sql` and paste or run it
4. Click the lightning bolt (⚡) to execute
5. Refresh the schema panel — you should see `ai_study_assistant` with 4 tables

Or run from the terminal:

```bash
mysql -u root -p < migration_full.sql
```

---

## Run the Flask App

```bash
python run.py
```

Visit: **http://localhost:5000**

Flask-SQLAlchemy will auto-create tables on first run (via `db.create_all()` in the app factory). The SQL migration file is provided for MySQL Workbench workflows and production deployments.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Flask 3, Python 3.10+ |
| Database | MySQL 8 + SQLAlchemy ORM |
| Auth | Flask-Login + Flask-Bcrypt |
| AI | OpenAI GPT-4o-mini |
| PDF Parsing | pdfplumber + PyPDF2 fallback |
| Frontend | Vanilla HTML/CSS/JS, dark theme |

---

## Notes

- File uploads are stored in `app/static/uploads/` (excluded from git)
- The AI chatbot is context-window limited to the first 5,000 characters of a note
- Quiz JSON is stored as a serialized array in the `quizzes.quiz_json` column
- All AI calls route through `app/ai_service.py` — swap models or providers there
