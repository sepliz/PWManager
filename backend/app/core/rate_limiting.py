import secrets
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.db.models import LoginAttempt
from app.config import settings
from app.utils.logging import logger


def check_rate_limit(email: str, ip_address: str, db: Session) -> bool:
    time_window = datetime.utcnow() - timedelta(minutes=settings.RATE_LIMIT_WINDOW_MINUTES)
    
    email_attempts = db.query(LoginAttempt).filter(
        LoginAttempt.email == email,
        LoginAttempt.attempt_time > time_window,
        LoginAttempt.success == 0
    ).count()
    
    ip_attempts = db.query(LoginAttempt).filter(
        LoginAttempt.ip_address == ip_address,
        LoginAttempt.attempt_time > time_window,
        LoginAttempt.success == 0
    ).count()
    
    if email_attempts >= settings.RATE_LIMIT_BY_EMAIL:
        logger.warning(f"Rate limit exceeded for email: {email}")
        return False
    
    if ip_attempts >= settings.RATE_LIMIT_BY_IP:
        logger.warning(f"Rate limit exceeded for IP: {ip_address}")
        return False
    
    return True


def log_login_attempt(email: str, ip_address: str, success: bool, db: Session):
    attempt = LoginAttempt(
        email=email,
        ip_address=ip_address,
        attempt_time=datetime.utcnow(),
        success=1 if success else 0
    )
    db.add(attempt)
    db.commit()


def cleanup_old_attempts(db: Session):
    one_day_ago = datetime.utcnow() - timedelta(hours=24)
    db.query(LoginAttempt).filter(
        LoginAttempt.attempt_time < one_day_ago
    ).delete()
    db.commit()


def should_cleanup() -> bool:
    return secrets.randbelow(100) < 5