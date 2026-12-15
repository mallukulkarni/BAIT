"""
BAIT API v1 — main router aggregating all sub-routers.
"""
from fastapi import APIRouter

from app.api.v1 import health, auth, users, simulator, analyzer, learn

api_router = APIRouter()

api_router.include_router(health.router, tags=["health"])
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(simulator.router, prefix="/simulator", tags=["simulator"])
api_router.include_router(analyzer.router, prefix="/analyze", tags=["analyzer"])
api_router.include_router(learn.router, prefix="/learn", tags=["learn"])
