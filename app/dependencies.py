from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from app.models.user import User
from app.core.security import decode_access_token

#Tells FastAPI: token come from POST /uth/login
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(token: str = Depends(oauth2_scheme)) -> User:
    """
    Algorithm:
    1. FastAPI extracts token from 'Authorization: Bearer <token>' header
    2. We decode + verify the JWT
    3. We look up the user in DB
    4. Return the User model — or raise 401 if anything fails
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        DETAIL="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    payload = decode_access_token(token)
    if not payload:
        raise credentials_exception
    
    email: str = payload.get("sub")  # "sub" = subject = who this token is for
    if not email:
        raise credentials_exception
    
    try:
        user = User.get(User.email == email)
        return user
    except User.DoesNotExist:
        raise credentials_exception
    
    