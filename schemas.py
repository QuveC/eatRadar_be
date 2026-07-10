from typing import Optional
from pydantic import BaseModel, EmailStr
from datetime import datetime

class Token(BaseModel):
    access_token: str
    token_type: str

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: Optional[str] = 'mahasiswa'

class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    is_active: bool
    role: str
    class Config:
        from_attributes = True

class LokasiCreate(BaseModel):
    title: str
    description: Optional[str] = None
    gambar: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None

class LokasiResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    gambar: Optional[str] = None
    owner_id: int
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    tanggal_post: Optional[datetime] = None
    class Config:
        from_attributes = True    
    