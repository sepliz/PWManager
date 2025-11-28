import base64
import secrets
from datetime import datetime, timedelta
from fastapi import APIRouter, HTTPException, status, Depends, Request
from sqlalchemy.orm import Session

from app.config import settings
from app.db.database import get_db
from app.db.models import User
from app.schemas.user import UserRegister, UserLogin, TokenResponse
from app.core.security import pwd_context, create_access_token, get_current_user
from app.core.csrf import create_csrf_token
from app.core.rate_limiting import (
    check_rate_limit,
    log_login_attempt,
    cleanup_old_attempts,
    should_cleanup
)
from app.utils.logging import log_security_event
from app.utils.memory import SecureString, secure_delete

router = APIRouter()


@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
def register(user_data: UserRegister, request: Request, db: Session = Depends(get_db)):
    client_ip = request.client.host if request.client else "unknown"
    
    try:
        with SecureString(user_data.password) as password:
            existing_user = db.query(User).filter(User.email == user_data.email).first()
            if existing_user:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Email already registered"
                )

            salt = secrets.token_bytes(32)
            hashed_password = pwd_context.hash(password)

            new_user = User(
                email=user_data.email,
                hashed_password=hashed_password,
                encryption_key_salt=base64.b64encode(salt).decode()
            )
            db.add(new_user)
            db.commit()
            db.refresh(new_user)

            log_security_event(
                event_type='REGISTRATION',
                user_id=new_user.id,
                ip_address=client_ip,
                outcome='SUCCESS',
                message=f"New user registered: {user_data.email}"
            )

            access_token = create_access_token(
                data={"sub": new_user.email},
                expires_delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
            )

            csrf_token = create_csrf_token(new_user.id, db)

            return {
                "access_token": access_token,
                "token_type": "bearer",
                "csrf_token": csrf_token
            }

    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Registration failed. Please try again."
        )
    finally:
        secure_delete(user_data.password)


@router.post("/login", response_model=TokenResponse)
def login(user_data: UserLogin, request: Request, db: Session = Depends(get_db)):
    client_ip = request.client.host if request.client else "unknown"
    
    if should_cleanup():
        cleanup_old_attempts(db)
    
    if not check_rate_limit(user_data.email, client_ip, db):
        log_security_event(
            event_type='LOGIN_RATE_LIMITED',
            user_id=0,
            ip_address=client_ip,
            outcome='BLOCKED',
            message=f"Rate limit exceeded for: {user_data.email}"
        )
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Too many login attempts. Please try again in 15 minutes."
        )
    
    try:
        with SecureString(user_data.password) as password:
            user = db.query(User).filter(User.email == user_data.email).first()

            if not user or not pwd_context.verify(password, user.hashed_password):
                log_login_attempt(user_data.email, client_ip, False, db)
                
                log_security_event(
                    event_type='LOGIN_FAILED',
                    user_id=user.id if user else 0,
                    ip_address=client_ip,
                    outcome='FAILED',
                    message=f"Failed login attempt for: {user_data.email}"
                )
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid email or password"
                )

            log_login_attempt(user_data.email, client_ip, True, db)
            
            user.last_login = datetime.utcnow()
            db.commit()

            log_security_event(
                event_type='LOGIN_SUCCESS',
                user_id=user.id,
                ip_address=client_ip,
                outcome='SUCCESS',
                message=f"User logged in: {user.email}"
            )

            access_token = create_access_token(
                data={"sub": user.email},
                expires_delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
            )

            csrf_token = create_csrf_token(user.id, db)

            return {
                "access_token": access_token,
                "token_type": "bearer",
                "csrf_token": csrf_token
            }

    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Login failed. Please try again."
        )
    finally:
        secure_delete(user_data.password)


@router.get("/csrf-token")
def get_csrf_token(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    csrf_token = create_csrf_token(current_user.id, db)
    return {"csrf_token": csrf_token}