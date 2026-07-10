
from fastapi import Depends,HTTPException
from fastapi.security import OAuth2PasswordBearer
from requests import Session

from database import get_db


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(status_code=401, detail="Token tidak valid")
