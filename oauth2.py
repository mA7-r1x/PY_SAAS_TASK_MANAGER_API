from jose import JWTError, jwt
from datetime import datetime, timedelta
from fastapi import Depends, status, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app import database, models
import os

# 1. Configuration (In production, these come from .env)
SECRET_KEY = os.getenv("SECRET_KEY", "your_ultra_secret_string_here")
ALGORITM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


# This tells FastAPI where to look for the token (the /login route)
oauth2_scheme = OAuth2PasswordBearer(tokenUrl = 'login')

def create_access_token(data: dict):
    to_encode = data.copy()

    # Set the expiration time
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})

    # Create the encoded JWT string
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITM)

    return encoded_jwt

