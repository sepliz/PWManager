from pydantic import BaseModel, Field, validator
import re
import bleach


class UserRegister(BaseModel):
    email: str = Field(..., min_length=5, max_length=255)
    password: str = Field(..., min_length=12, max_length=128)

    @validator('email')
    def validate_email(cls, v):
        v = bleach.clean(v.strip().lower())
        email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_regex, v):
            raise ValueError('Invalid email format')
        return v

    @validator('password')
    def validate_password(cls, v):
        if len(v) < 12:
            raise ValueError('Password must be at least 12 characters')
        if not re.search(r'[A-Z]', v):
            raise ValueError('Password must contain uppercase letter')
        if not re.search(r'[a-z]', v):
            raise ValueError('Password must contain lowercase letter')
        if not re.search(r'[0-9]', v):
            raise ValueError('Password must contain digit')
        if not re.search(r'[!@#$%^&*()_+=\[\]{};:,.<>?/\\|`~\-]', v):
            raise ValueError('Password must contain special character')
        return v


class UserLogin(BaseModel):
    email: str
    password: str

    @validator('email')
    def validate_email(cls, v):
        v = bleach.clean(v.strip().lower())
        return v


class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    csrf_token: str