from fastapi import APIRouter, HTTPException, status
from app.schemas.user import UserRegister, UserLogin, UserResponse, TokenResponse
from app.models.user import User
from app.core.security import hash_password, verify_password, create_access_token

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=UserResponse, status_code=201)
def register(user_data: UserRegister):
    """
    Algorithm:
    1. Check if email already exists → 400 if yes
    2. Hash the password
    3. Create user in DB
    4. Return user (schema strips out hashed_password)
    """
    if User.select().where(User.email == user_data.email).exist():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    user =  User.create(
        email=user_data.email,
        hashed_password=hash_password(user_data.password)
    )
    return user

@router.post("/login", response_model=TokenResponse)
def login(credentials: UserLogin):
    """
    Algorithm:
    1. Find user by email → 401 if not found
    2. Verify password against stored hash → 401 if wrong
    3. Create JWT token with user's email as subject
    4. Return token
    Note: We return the SAME error for wrong email AND wrong password.
    This prevents 'user enumeration' attacks — hackers can't tell which one failed.
    """
    try:
        user = User.get(User.email == credentials.email)
    except User.DoesNotExist:
        raise HTTPException(status_code=401, detail="invalid credentials")

    if not verify_password(credentials.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token(data={"sub": user.email}) 
    return  {"access_token": token, "token_type": "bearer"}  