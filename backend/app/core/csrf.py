import secrets
from datetime import datetime, timedelta
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.db.models import CSRFToken
from app.config import settings


def create_csrf_token(user_id: int, db: Session) -> str:
    token = secrets.token_urlsafe(32)
    expires_at = datetime.utcnow() + timedelta(hours=settings.CSRF_TOKEN_EXPIRE_HOURS)

    db.query(CSRFToken).filter(
        CSRFToken.user_id == user_id,
        CSRFToken.expires_at < datetime.utcnow()
    ).delete()

    csrf_token = CSRFToken(
        user_id=user_id,
        token=token,
        expires_at=expires_at
    )
    db.add(csrf_token)
    db.commit()

    return token


def verify_csrf_token(token: str, user_id: int, db: Session) -> bool:
    csrf = db.query(CSRFToken).filter(
        CSRFToken.token == token,
        CSRFToken.user_id == user_id,
        CSRFToken.expires_at > datetime.utcnow()
    ).first()

    if not csrf:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid or expired CSRF token"
        )

    return True