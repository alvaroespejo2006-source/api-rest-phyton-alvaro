from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional


# Schema base alineado con models/user.py
class UserBase(BaseModel):
    username: str = Field(..., max_length=50, min_length=3, example="juanpablo")
    email: EmailStr = Field(..., example="juan@example.com")


class UserCreate(UserBase):
    password: str = Field(..., min_length=6, example="secreto123")


class UserUpdate(BaseModel):
    username: Optional[str] = Field(None, max_length=50, min_length=3)
    email: Optional[EmailStr] = None
    is_active: Optional[bool] = None


class UserOut(BaseModel):
    id: int
    username: str
    email: str
    is_active: bool

    class Config:
        from_attributes = True


class UserDeleteResponse(BaseModel):
    message: str


class UserItemResponse(BaseModel):
    success: bool
    message: str
    data: UserOut

    class Config:
        from_attributes = True


class UserListResponse(BaseModel):
    success: bool
    message: str
    data: List[UserOut]


class Token(BaseModel):
    access_token: str
    token_type: str