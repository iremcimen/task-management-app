from fastapi import HTTPException, status, Request
from src.user.dtos import UserScheme, LoginSchema
from sqlalchemy.orm import Session
from src.user.models import UserModel
from pwdlib import PasswordHash
from src.utils.settings import settings
from datetime import datetime, timedelta
import jwt
from jwt.exceptions import InvalidTokenError

password_hash = PasswordHash.recommended()

def get_password_hash(password):
    return password_hash.hash(password)

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)


def register(body:UserScheme, db:Session):
    is_user = db.query(UserModel).filter(UserModel.username == body.username).first() #Username validation(no duplicate username)

    if is_user:
        raise HTTPException(400, detail="Username already exist..")
    
    is_user = db.query(UserModel).filter(UserModel.email == body.email).first() #Email validation(must be unique)

    if is_user:
        raise HTTPException(400, detail="Email address already exist..")
    
    hash_password = get_password_hash(body.password) #bodyden kullanıcıdan gelen şifreyi hashliyoruz
    
    new_user = UserModel(
        name = body.name,
        username = body.username,
        hash_password = hash_password,
        email = body.email
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def login_user(body:LoginSchema, db:Session):
    user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You entered wrong username")
    
    if not verify_password(body.password, user.hash_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You entered wrong password")

    exp_time = datetime.now() + timedelta(settings.EXP_TIME)
    
    token = jwt.encode({"_id":user.id, "exp":exp_time.timestamp()}, settings.SECRET_KEY, settings.ALGORITHM) #exp tokenın bitiş zamanı

    return {"token":token}


