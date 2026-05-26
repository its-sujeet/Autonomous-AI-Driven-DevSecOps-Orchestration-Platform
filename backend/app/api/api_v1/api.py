from fastapi import APIRouter
from app.api.api_v1.endpoints import scans, auth

api_router = APIRouter()
api_router.include_router(scans.router, prefix="/scans", tags=["scans"])
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
