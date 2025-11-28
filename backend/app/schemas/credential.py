from pydantic import BaseModel, Field, validator
from typing import Optional
from datetime import datetime
import bleach


class CredentialCreate(BaseModel):
    site: str = Field(..., min_length=1, max_length=255)
    username: Optional[str] = Field(None, max_length=255)
    password: str = Field(..., min_length=1, max_length=1000)
    csrf_token: str

    @validator('site', 'username')
    def sanitize_text(cls, v):
        if v:
            return bleach.clean(v.strip())
        return v


class CredentialUpdate(BaseModel):
    site: Optional[str] = Field(None, min_length=1, max_length=255)
    username: Optional[str] = Field(None, max_length=255)
    password: Optional[str] = Field(None, min_length=1, max_length=1000)
    csrf_token: str

    @validator('site', 'username')
    def sanitize_text(cls, v):
        if v:
            return bleach.clean(v.strip())
        return v


class CredentialResponse(BaseModel):
    id: int
    site: str
    username: Optional[str]
    password: str
    created_at: datetime
    updated_at: datetime