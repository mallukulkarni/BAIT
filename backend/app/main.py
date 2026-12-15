"""
BAIT — Cyber Safety and Digital Fraud Awareness Platform
FastAPI application entry point.
"""
import logging

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.core.config import settings
from app.api.v1.router import api_router
from app.database import init_db
from app.services.seed_data import seed_data
from app.database import SessionLocal

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="BAIT API",
    description="Cyber Safety and Digital Fraud Awareness Platform API",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_origin_regex=r"^https?://(localhost|127\.0\.0\.1)(:\d+)?$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    logger.error("Unhandled exception: %s", exc, exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"detail": "An internal server error occurred. Please try again later."},
    )


@app.on_event("startup")
def on_startup():
    logger.info("Initialising database…")
    init_db()
    db = SessionLocal()
    try:
        seed_data(db)
        logger.info("Seed data check complete.")
    finally:
        db.close()
    logger.info("BAIT API ready.")


# Include all v1 routes under /api/v1
app.include_router(api_router, prefix="/api/v1")


@app.get("/", include_in_schema=False)
def root():
    return {"message": "BAIT API is running. Visit /api/docs for documentation."}
