from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.config import settings
from app.database import Base, engine, ensure_database_exists
from app import models  # noqa: F401 -- registers all models on Base.metadata
from app.routers import (
    account,
    attempts,
    auth,
    books,
    cms,
    courses,
    google_auth,
    levels,
    math,
    quiz_sessions,
    reviews,
    subjects,
)

VIDEOS_DIR = Path(__file__).resolve().parent.parent / "static" / "videos"
SUBJECTS_DIR = Path(__file__).resolve().parent.parent / "subjects"


@asynccontextmanager
async def lifespan(app: FastAPI):
    ensure_database_exists()
    Base.metadata.create_all(bind=engine)
    VIDEOS_DIR.mkdir(parents=True, exist_ok=True)
    SUBJECTS_DIR.mkdir(parents=True, exist_ok=True)
    yield


app = FastAPI(title="Course API", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/videos", StaticFiles(directory=str(VIDEOS_DIR), check_dir=False), name="videos")
app.mount("/subjects", StaticFiles(directory=str(SUBJECTS_DIR), check_dir=False), name="subjects")

app.include_router(auth.router)
app.include_router(google_auth.router)
app.include_router(account.router)
app.include_router(levels.router)
app.include_router(subjects.router)
app.include_router(courses.router)
app.include_router(attempts.router)
app.include_router(quiz_sessions.router)
app.include_router(math.router)
app.include_router(books.router)
app.include_router(cms.router)
app.include_router(reviews.router)


@app.get("/api/health")
def health():
    return {"status": "ok"}
