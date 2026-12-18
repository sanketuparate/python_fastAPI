from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from src.user import controller
from src.user.dtos import (
    LoginResponseSchema,
    LoginSchema,
    UserMessageResponseSchema,
    UserSchema,
)
from src.utils.db import get_db

user_routes = APIRouter(prefix="/user")

@user_routes.post(
    "/register",
    response_model=UserMessageResponseSchema,
    status_code=status.HTTP_201_CREATED,
)
def register_user(body: UserSchema, db: Session = Depends(get_db)):
    return controller.register(body, db)

@user_routes.post(
    "/login",
    response_model=LoginResponseSchema,
    status_code=status.HTTP_200_OK,
)
def login_user(body: LoginSchema, db: Session = Depends(get_db)):
    return controller.login(body, db)