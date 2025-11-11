from pydantic import BaseModel, EmailStr, Field

class UserBase(BaseModel):
    email: EmailStr = Field(..., example="usuario@ejemplo.com")

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: int = Field(..., example=1)

    class Config:
        from_attributes = True