# Course

A course-based learning and test-prep platform for Indonesian students — UAS
(semester exam) practice for SD, SMP, and SMA/MA/SMK, plus UTBK (university
entrance exam) practice. Built with a FastAPI backend, a SvelteKit frontend,
and a MySQL database.

## Stack

- **Backend**: Python 3.14, FastAPI, SQLAlchemy 2.x, MySQL (via PyMySQL)
- **Frontend**: SvelteKit (Svelte 5, plain JavaScript), no CSS framework
- **Auth**: email + password login, JWT bearer tokens
- **Database**: MySQL, run locally through [Laragon](https://laragon.org/).
  The `course` database and all its tables are created automatically by the
  backend (SQLAlchemy `CREATE DATABASE IF NOT EXISTS` + `Base.metadata.create_all`)
  — there is no manual SQL setup and no migration files to run.

## Prerequisites

- Python 3.11+ (tested on 3.14)
- Node.js 20+ / npm
- Laragon (or any MySQL 8 server) running and reachable at `127.0.0.1:3306`

## Backend setup

```powershell
cd BACKEND
python -m venv venv
venv\Scripts\python.exe -m pip install --upgrade pip
venv\Scripts\pip.exe install -r requirements.txt
Copy-Item .env.example .env      # edit DB_USER/DB_PASSWORD if your Laragon MySQL differs from the default (root, no password)
venv\Scripts\python.exe seed.py  # creates the database + tables, seeds curriculum data and the demo user (safe to re-run)
venv\Scripts\python.exe -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

The API is now running at http://127.0.0.1:8000 (docs at `/docs`).

> If PowerShell blocks `venv\Scripts\Activate.ps1`, the commands above avoid
> activation entirely by calling `venv\Scripts\python.exe` / `pip.exe` directly.

## Frontend setup

```powershell
cd FRONTEND
npm install
Copy-Item .env.example .env      # only needed if your backend isn't at http://127.0.0.1:8000
npm run dev
```

The app is now running at http://localhost:5173.

## Demo login

```
email:    daffa@gmail.com
password: 1234567890
```

## What's seeded

`BACKEND/seed.py` populates:

- 4 education levels: SD, SMP, SMA/MA/SMK, UTBK
- 17 subjects across those levels (Matematika, Bahasa Indonesia, IPA, Bahasa
  Inggris, Fisika, Kimia, Biologi, and the four UTBK subtests)
- 30 courses (2 per SD/SMP/SMA subject, 1 per UTBK subtest)
- 150 multiple-choice questions with explanations
- 1 demo user

Re-running `seed.py` is safe — it looks up levels/subjects/courses by their
unique code before inserting, and refreshes each course's questions to match
what's defined in the script.

## Project structure

```
BACKEND/
  app/
    main.py        FastAPI app, CORS, startup (DB provisioning)
    config.py       Settings loaded from .env
    database.py      SQLAlchemy engine/session + dynamic DB/table creation
    security.py       bcrypt hashing + JWT
    deps.py             auth dependency (get_current_user)
    models/               SQLAlchemy ORM models
    schemas/               Pydantic request/response models
    routers/                 auth, levels, subjects, courses, attempts
  seed.py           Idempotent seed script (curriculum data + demo user)

FRONTEND/
  src/
    routes/         Pages: dashboard, login, register, course detail,
                     quiz, results, history
    lib/
      api.js         Fetch wrapper for the backend API
      stores/auth.svelte.js   JWT/user state, persisted to localStorage
      components/     NavBar, LevelCard, SubjectPill, CourseCard, QuestionCard
```

## Notes for future changes

- `Base.metadata.create_all()` only creates tables that don't exist yet — it
  does not alter existing tables. If you change a model's columns, drop the
  affected table (or the whole `course` database) and re-run `seed.py`.
- Question answer keys (`correct_option`, `explanation`) are only ever sent
  to the client as part of a graded attempt response — the question-listing
  endpoint used before submission never includes them.
