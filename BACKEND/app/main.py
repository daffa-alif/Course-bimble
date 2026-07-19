from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import Base, engine, ensure_database_exists
from app import models  # noqa: F401 -- registers all models on Base.metadata
from app.routers import attempts, auth, courses, levels, subjects


@asynccontextmanager
async def lifespan(app: FastAPI):
    ensure_database_exists()
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Course API", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(levels.router)
app.include_router(subjects.router)
app.include_router(courses.router)
app.include_router(attempts.router)


@app.get("/api/health")
def health():
    return {"status": "ok"}
