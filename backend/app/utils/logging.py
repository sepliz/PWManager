import logging
import os
import re
from logging.handlers import RotatingFileHandler
from app.config import settings


class SensitiveDataFilter(logging.Filter):
    def filter(self, record):
        if hasattr(record, 'msg'):
            msg = str(record.msg)
            msg = re.sub(r'password["\s:=]+[^"\s&]+', 'password=<REDACTED>', msg)
            msg = re.sub(r'master_password["\s:=]+[^"\s&]+', 'master_password=<REDACTED>', msg)
            msg = re.sub(r'Bearer\s+[A-Za-z0-9\-._~+/]+=*', 'Bearer <REDACTED>', msg)
            msg = re.sub(r'csrf_token["\s:=]+[^"\s&]+', 'csrf_token=<REDACTED>', msg)
            msg = re.sub(r"'X-Master-Password':\s*'[^']+'", "'X-Master-Password': '<REDACTED>'", msg)
            msg = re.sub(r'"X-Master-Password":\s*"[^"]+"', '"X-Master-Password": "<REDACTED>"', msg)
            record.msg = msg
        return True


class StructuredFormatter(logging.Formatter):
    def format(self, record):
        event_type = getattr(record, 'event_type', 'GENERAL')
        user_id = getattr(record, 'user_id', 'N/A')
        ip_address = getattr(record, 'ip_address', 'N/A')
        outcome = getattr(record, 'outcome', 'N/A')
        
        timestamp = self.formatTime(record, '%Y-%m-%d %H:%M:%S')
        formatted = f"{event_type} | UserID:{user_id} | {timestamp} | IP:{ip_address} | {outcome} | {record.getMessage()}"
        
        if record.exc_info:
            formatted += '\n' + self.formatException(record.exc_info)
        
        return formatted


def setup_logging():
    if not os.path.exists('logs'):
        os.makedirs('logs')

    console_handler = logging.StreamHandler()
    console_handler.setLevel(getattr(logging, settings.LOG_LEVEL))
    console_handler.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))

    file_handler = RotatingFileHandler(
        'logs/app.log',
        maxBytes=settings.LOG_MAX_BYTES,
        backupCount=settings.LOG_BACKUP_COUNT,
        encoding='utf-8'
    )
    file_handler.setLevel(getattr(logging, settings.LOG_LEVEL))
    file_handler.setFormatter(StructuredFormatter())

    security_handler = RotatingFileHandler(
        'logs/security.log',
        maxBytes=settings.LOG_MAX_BYTES,
        backupCount=settings.LOG_BACKUP_COUNT * 2,
        encoding='utf-8'
    )
    security_handler.setLevel(getattr(logging, settings.LOG_LEVEL))
    security_handler.setFormatter(StructuredFormatter())

    logging.basicConfig(
        level=getattr(logging, settings.LOG_LEVEL),
        handlers=[console_handler, file_handler]
    )

    logger = logging.getLogger(__name__)
    logger.addFilter(SensitiveDataFilter())

    security_logger = logging.getLogger('security')
    security_logger.addHandler(security_handler)
    security_logger.addFilter(SensitiveDataFilter())

    logging.getLogger("uvicorn.access").addFilter(SensitiveDataFilter())

    return logger, security_logger


logger, security_logger = setup_logging()


def log_security_event(event_type: str, user_id: int, ip_address: str, outcome: str, message: str):
    extra = {
        'event_type': event_type,
        'user_id': user_id,
        'ip_address': ip_address,
        'outcome': outcome
    }
    logger.info(message, extra=extra)
    security_logger.info(message, extra=extra)