from typing import Tuple
from fastapi import APIRouter, Depends, Request
from sqlmodel import Session
from db.postgresql import PostgreSQL
from models.response_model import ResponseModel
from models.user_model import GoogleToken, Users
from services.user_service import UserService

router = APIRouter()


@router.post("/register")
async def user_register(
    request: Request,
    user: Users,
    user_service=Depends(UserService),
    db: Session = Depends(PostgreSQL.getDb),
):
    resp = user_service.register_user(db, user)
    return resp


@router.post("/login")
async def user_login(
    request: Request,
    token: GoogleToken,
    user_service=Depends(UserService),
    db: Session = Depends(PostgreSQL.getDb),
):
    user = user_service.userlogin(db, token)
    # user_categories = user_service.get_user_categories(db, user.id)
    # print(user_categories)
    return user
