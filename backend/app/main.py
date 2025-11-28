from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware

from app.config import settings
from app.db.database import engine
from app.db.models import Base
from app.middleware.security_headers import SecurityHeadersMiddleware
from app.api.v1 import auth, credentials

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Secure Password Manager API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(SecurityHeadersMiddleware)
app.add_middleware(TrustedHostMiddleware, allowed_hosts=settings.ALLOWED_HOSTS)

app.include_router(auth.router, prefix="/api", tags=["auth"])
app.include_router(credentials.router, prefix="/api/credentials", tags=["credentials"])


@app.get("/api/health")
def health_check():
    return {"status": "healthy"}