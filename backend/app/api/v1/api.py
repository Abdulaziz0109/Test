
from fastapi import APIRouter

from app.api.v1.endpoints import (
    users, 
    children, 
    kindergartens, 
    clubs, 
    attendance, 
    payments
)

api_router = APIRouter()
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(children.router, prefix="/children", tags=["children"])
api_router.include_router(kindergartens.router, prefix="/kindergartens", tags=["kindergartens"])
api_router.include_router(clubs.router, prefix="/clubs", tags=["clubs"])
api_router.include_router(attendance.router, prefix="/attendance", tags=["attendance"])
api_router.include_router(payments.router, prefix="/payments", tags=["payments"])
