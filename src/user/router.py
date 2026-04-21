from fastapi import APIRouter, Depends, status, Request
from sqlalchemy.orm import Session
from src.utils.db import get_db
from src.user.dtos import UserScheme, UserResponseScheme, LoginSchema
from src.user import controller
from src.utils.helpers import is_authenticated


user_routes = APIRouter(prefix="/user")

# http://127.0.0.1:8000/user/register
@user_routes.post("/register", response_model=UserResponseScheme, status_code=status.HTTP_201_CREATED)
def register(body:UserScheme, db:Session = Depends(get_db)):
    return controller.register(body, db)

# http://127.0.0.1:8000/user/login
@user_routes.post("/login", status_code=status.HTTP_200_OK)
def login(body:LoginSchema, db:Session = Depends(get_db)):
    return controller.login_user(body, db)
    
# http://127.0.0.1:8000/user/is_auth
@user_routes.get("/is_auth",response_model=UserResponseScheme, status_code=status.HTTP_200_OK)
def is_auth(request:Request, db:Session=Depends(get_db)):
    return is_authenticated(request, db)