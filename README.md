# Course

A course-based learning and test-prep platform for Indonesian students — UAS
(semester exam) practice for SD, SMP, and SMA/MA/SMK, UTBK (university
entrance exam) practice, and a dedicated Matematika (Kelas 7-12) learning
section with real materi excerpts and worked examples grounded in the
official Kemdikbud curriculum, plus a library of installable reference
textbooks. Built with a FastAPI backend, a SvelteKit frontend, MySQL, and
Redis.

## Stack

- **Backend**: Python 3.14, FastAPI, SQLAlchemy 2.x, MySQL (via PyMySQL), Redis
- **Frontend**: SvelteKit (Svelte 5, plain JavaScript) — TailwindCSS for the
  Math/AIDA/library/video pages, hand-rolled CSS for the original course and
  progress-dashboard pages
- **Auth**: email + password login, Google OAuth login, JWT bearer tokens,
  admin flag on `users`. Books, CMS videos, and AI Tutor all require a
  logged-in session — enforced both in the backend (`get_current_user`
  dependency, not just optional) and in the frontend (route guards that
  redirect to `/login`). Anonymous visitors only see the marketing landing
  pages (`/`, `/math`) and the auth pages.
- **Database**: MySQL, run locally through [Laragon](https://laragon.org/).
  The `course` database and all its tables are created automatically by the
  backend (SQLAlchemy `CREATE DATABASE IF NOT EXISTS` + `Base.metadata.create_all`)
  — there is no manual SQL setup and no migration files to run.
- **Session-based quizzes**: in-progress quiz answers live in Redis (so a
  refresh doesn't lose progress) and only get graded + written to MySQL when
  the quiz is submitted, at which point the Redis session is deleted.
- **Reference book library**: `BACKEND/subjects/` is the root folder for
  installable reference textbooks, organized by subject (currently just
  `Math/`). Users can browse and "install" (bookmark to their personal
  library) any book; the file itself is served straight off disk.

## Prerequisites

- Python 3.11+ (tested on 3.14)
- Node.js 20+ / npm
- Laragon (or any MySQL 8 + Redis server) running, MySQL reachable at
  `127.0.0.1:3306` and Redis at `127.0.0.1:6379`

## Backend setup

```powershell
cd BACKEND
python -m venv venv
venv\Scripts\python.exe -m pip install --upgrade pip
venv\Scripts\pip.exe install -r requirements.txt
Copy-Item .env.example .env      # edit DB_USER/DB_PASSWORD/REDIS_* if your Laragon setup differs from the defaults
venv\Scripts\python.exe seed.py  # creates the database + tables, seeds all dummy data (safe to re-run)
venv\Scripts\python.exe -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

The API is now running at http://127.0.0.1:8000 (docs at `/docs`).

> If PowerShell blocks `venv\Scripts\Activate.ps1`, the commands above avoid
> activation entirely by calling `venv\Scripts\python.exe` / `pip.exe` directly.

> Laragon's bundled Redis (5.x) predates the RESP3 handshake newer `redis-py`
> defaults to — `app/redis_client.py` forces `protocol=2` so it connects.

> `BACKEND/subjects/` (the reference-book PDFs, ~650MB) is gitignored due to
> size. It's expected to already be present on disk locally; if it's ever
> missing, the book catalog still loads but "Baca PDF" links 404 until the
> files are restored to `BACKEND/subjects/Math/...`.

### Google OAuth (optional)

"Masuk/Daftar dengan Google" is fully wired up but **inert until you supply
real credentials** — without them `GET /api/auth/google/login` responds
`503` and the button effectively does nothing.

1. In [Google Cloud Console](https://console.cloud.google.com/) → APIs &
   Services → Credentials → **Create Credentials → OAuth client ID** → type
   **Web application**.
2. Authorized redirect URI: `http://127.0.0.1:8000/api/auth/google/callback`
   (must match `GOOGLE_REDIRECT_URI` in `.env` exactly).
3. Copy the Client ID and Client Secret into `BACKEND/.env`:
   ```
   GOOGLE_CLIENT_ID=...
   GOOGLE_CLIENT_SECRET=...
   ```
4. Restart the backend. First-time Google sign-in creates a local `User` row
   linked by `google_id` (or links to an existing account with the same
   email); the login itself still issues our own JWT, so nothing else about
   the auth model changes.

## Frontend setup

```powershell
cd FRONTEND
npm install
Copy-Item .env.example .env      # only needed if your backend isn't at http://127.0.0.1:8000
npm run dev
```

The app is now running at http://localhost:5173.

## Logins

```
demo user:  daffa@gmail.com / 1234567890
admin user: admin@gmail.com / adminajah   (is_admin=true, can manage CMS content)
```

## What's seeded

`BACKEND/seed.py` populates:

- 4 education levels (SD, SMP, SMA/MA/SMK, UTBK), 17 subjects, 30 courses,
  150 multiple-choice questions with explanations
- 6 math grades (Kelas 7-12), 18 topics, 54 worked example problems with
  step-by-step solutions — topics, chapter labels, and each topic's "Materi
  dari Buku" excerpt are grounded in the actual text of the Kemdikbud "Buku
  Siswa" Kurikulum Merdeka textbooks (read directly from the source PDFs,
  not paraphrased), with a page citation and a link back to the source book
- 18 cataloged reference books (student books + a few enrichment/lanjut
  editions for grades 7-12, plus one general SMA reference), installable
  into a per-user library
- 10 demo quiz attempts for the demo user, spread over the last two weeks
  with an improving trend, so the progress dashboard has something to show
  out of the box
- 5 CMS video entries (metadata only — `video_path` points at a filename
  under `BACKEND/static/videos/` that doesn't exist yet; drop a matching
  file there to make it playable)
- 6 dummy course reviews
- 1 demo user (with 3 books pre-installed), 1 admin user

Re-running `seed.py` is safe — it looks up levels/subjects/courses/grades/
topics/books by their unique code/title before inserting. Course questions
are **upserted in place** (matched by course + order, not deleted and
recreated) specifically so re-seeding never breaks once real `QuizAnswer`
rows exist that reference them by foreign key.

## Project structure

```
BACKEND/
  app/
    main.py        FastAPI app, CORS, static /videos + /subjects mounts, startup (DB provisioning)
    config.py       Settings loaded from .env (DB, JWT, Redis)
    database.py      SQLAlchemy engine/session + dynamic DB/table creation
    redis_client.py    Redis connection (RESP2, for Laragon's older Redis)
    security.py       bcrypt hashing + JWT
    deps.py             auth deps (get_current_user, get_current_admin, get_current_user_optional)
    models/               SQLAlchemy ORM models (course content, math, books, CMS, reviews)
    schemas/               Pydantic request/response models
    routers/                 auth, google_auth (OAuth login/callback), account (Plus upgrade),
                             levels, subjects, courses, attempts (+ /stats),
                             quiz_sessions (Redis), math, books, cms, reviews
  static/videos/    Video file storage (empty placeholder folder)
  subjects/         Root for installable reference books (Math/... — gitignored, ~650MB)
  seed.py           Idempotent seed script (all dummy data)

FRONTEND/
  src/
    routes/
      /                          HomeLanding (AIDA) for anonymous visitors, Dashboard (level ->
                                  subject -> course browse) for authenticated users -- same route, if/else
      /login, /register           auth (email/password + "Masuk/Daftar dengan Google")
      /login/google-callback      consumes the JWT the backend hands off after a Google OAuth round trip
      /courses/[id]               course detail + reviews
      /quiz/[courseId]            quiz-taking (Redis session-backed, with timer)
      /results/[attemptId]        graded result + explanations
      /history                    progress-statistics dashboard (charts, streak, per-subject breakdown)
      /math                       AIDA sales landing page (Tailwind) -- public
      /math/belajar                grade -> topic -> worked-problem browsing, with a real book excerpt per topic -- public
      /math/buku                   reference book library (browse, filter by grade, install/uninstall) -- requires login
      /videos                     CMS video listing (placeholders until files are uploaded) -- requires login
      /plus                       Course Plus pricing page + dummy checkout (no real payment gateway)
      /ai-tutor                   Learn with AI demo -- requires login + Plus
    lib/
      api.js                      Fetch wrapper for the backend API
      stores/auth.svelte.js       JWT/user state, persisted to localStorage, initialized at layout-script
                                   top level (not onMount) so protected pages never race it on a hard reload
      actions/reveal.js           Lightweight scroll-reveal (IntersectionObserver + CSS, no deps)
      actions/countUp.js          Lightweight count-up-on-scroll for stat tiles (no deps)
      components/                 NavBar (brand is a home icon when authenticated, "Course" text
                                   otherwise), HomeLanding, Dashboard, LevelCard, SubjectPill,
                                   CourseCard, QuestionCard, ReviewSection, StatTile,
                                   ScoreTrendChart, SubjectBarChart, AiChatWalkthrough (chat-bubble UI,
                                   CSS-only typing/entrance animation, hover-to-expand steps via a
                                   grid-template-rows transition)
```

## Course Plus & Learn with AI (prototype, no real integrations)

- `users.is_plus` gates access to `/ai-tutor`. `POST/DELETE` isn't used here —
  `POST /api/account/upgrade-plus` (dummy checkout, card fields are shape-
  validated only and never stored) and `POST /api/account/downgrade-plus`
  (for demo convenience, e.g. re-testing the upsell) just flip the flag.
- **There is no real AI.** `/ai-tutor` reuses the existing `MathProblem.
  solution_steps` data (same content as `/math/belajar`) and presents it as
  a simulated AI chat — a visible "🧪 Demo" disclaimer says so on the page.
  Wiring up a real model later means replacing the data source inside
  `AiChatWalkthrough.svelte`, not the animation/paywall/checkout scaffolding
  around it.
- The step-reveal animation is intentionally hover/CSS-only per spec: no JS
  timers drive it. The chat "typing" illusion and staggered bubble entrance
  use `animation-delay` math in CSS; the per-step expand-on-hover uses the
  `grid-template-rows: 0fr → 1fr` technique (a click toggle is layered on
  for touch devices, since they have no hover).
- Demo user ships with `is_plus=false` on purpose, so the upgrade flow
  (`/plus` → checkout → success → `/ai-tutor`) has something to demonstrate
  on first login instead of already being unlocked.

## Notes for future changes

- `Base.metadata.create_all()` only creates tables that don't exist yet — it
  does not alter existing tables. If you change a model's columns, drop the
  affected table (or the whole `course` database) and re-run `seed.py`. (This
  bit `users.is_admin` and `math_topics.book_id`/`source_excerpt`/
  `source_page` during development — each needed a manual `ALTER TABLE`
  once, which is why this note exists.)
- Question answer keys (`correct_option`, `explanation`) are only ever sent
  to the client as part of a graded attempt response — the question-listing
  endpoint used before submission never includes them.
- Quiz sessions in Redis expire after 45 minutes (`QUIZ_SESSION_TTL_SECONDS`)
  if never submitted.
- CMS content creation/deletion (`POST`/`DELETE /api/cms/content`) requires
  an admin JWT; there's no admin dashboard UI yet, only the public read-only
  `/videos` listing page.
- `GET /api/books` is public but personalizes `is_installed` when a bearer
  token is sent — the frontend passes `auth: true` on that call specifically
  so a logged-in user's install state shows correctly (an earlier version of
  this call omitted it and always read as "not installed").
- Any public-but-personalizable endpoint added later should default to
  `get_current_user_optional` on the backend and remember to pass
  `auth: true` from `api.js` — it's opt-in on both ends, not automatic.
