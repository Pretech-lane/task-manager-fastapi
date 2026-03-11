from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserRegister(BaseModel):
    email: EmailStr
    password: str

class Login(BaseModel):
    email: EmailStr
    password: str 

class UserResponse(BaseModel):
    id: int
    email: str 
    password: str
    created_at: datetime

    class Config:
        from_attributres = True

class TokenResponse(BaseModel):
    """"Returned after successful login. """  
    access_token: str
    token_type: str = "bearer"      



class UserCreate(BaseModel):
    name: str
    email: str
    age: Optional[int] = None


class UserResponse(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        from_attributes = True    
    