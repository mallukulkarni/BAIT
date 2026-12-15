from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, field_validator


class RegisterRequest(BaseModel):
    email: EmailStr
    display_name: str
    password: str
    language: Optional[str] = "en"
    literacy_level: Optional[str] = "beginner"

    @field_validator("password")
    @classmethod
    def password_min_length(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError("Password must be at least 8 characters")
        return v

    @field_validator("language")
    @classmethod
    def valid_language(cls, v: Optional[str]) -> Optional[str]:
        if v and v not in ("en", "kn", "hi"):
            raise ValueError("language must be one of: en, kn, hi")
        return v

    @field_validator("literacy_level")
    @classmethod
    def valid_literacy(cls, v: Optional[str]) -> Optional[str]:
        if v and v not in ("beginner", "intermediate", "advanced"):
            raise ValueError("literacy_level must be one of: beginner, intermediate, advanced")
        return v


class UserOut(BaseModel):
    id: int
    email: str
    display_name: str

    model_config = {"from_attributes": True}


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut
