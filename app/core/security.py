from passlib.context import CryptContext
from jose import JWTError, jwt
from datetime import datetime, timedelta
from app.core.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

## Password Utilities
def hash_password(plain_password: str) ->str:
    """"Takes 'mypassword' -> returns '$2b$12$...' """
    return pwd_context.hash(plain_password)

def verify_password(plain_password: str) ->str:
    """Hashes the plain input and compares to the stored hash."""
    return pwd_context.verify(plain_password)

## JWT Utilities
def create_access_token(data: dict) -> str:
    """
    Algorithm:
    1. Take a payload dict e.g. {"sub": "user@email.com"}
    2. Add expiry timestamp
    3. Sign it with SECRET_KEY using HS256 algorithm
    4. Return the token string
    """
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

def decode_access_token(token: str) -> dict | None:
    """
    Reverse of create. Verifies signature + expiry.
    Returns payload dict or None if invalid/expired.
    """
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload
    except JWTError:
        return None