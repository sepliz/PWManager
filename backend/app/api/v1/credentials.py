import base64
from typing import List
from fastapi import APIRouter, HTTPException, status, Depends, Request, Response
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db.models import User, Credential
from app.schemas.credential import CredentialCreate, CredentialUpdate, CredentialResponse
from app.core.security import get_current_user
from app.core.csrf import verify_csrf_token
from app.core.encryption import derive_encryption_key, encrypt_password, decrypt_password
from app.utils.logging import logger
from app.utils.memory import secure_delete

router = APIRouter()


@router.post("/", response_model=CredentialResponse, status_code=status.HTTP_201_CREATED)
def create_credential(
    request: Request,
    credential_data: CredentialCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        verify_csrf_token(credential_data.csrf_token, current_user.id, db)

        salt = base64.b64decode(current_user.encryption_key_salt)
        master_password = request.headers.get("X-Master-Password", "")
        
        if not master_password:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Master password required"
            )

        encryption_key = derive_encryption_key(master_password, salt)
        encrypted_password = encrypt_password(credential_data.password, encryption_key)

        new_credential = Credential(
            user_id=current_user.id,
            site=credential_data.site,
            username=credential_data.username,
            encrypted_password=encrypted_password,
            notes=None
        )
        
        db.add(new_credential)
        db.commit()
        db.refresh(new_credential)

        logger.info(f"Credential created for user {current_user.email}")

        return CredentialResponse(
            id=new_credential.id,
            site=new_credential.site,
            username=new_credential.username,
            password=credential_data.password,
            created_at=new_credential.created_at,
            updated_at=new_credential.updated_at
        )
    except HTTPException:
        raise
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create credential"
        )
    finally:
        if 'master_password' in locals():
            secure_delete(master_password)


@router.get("/", response_model=List[CredentialResponse])
def get_credentials(
    request: Request,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        credentials = db.query(Credential).filter(
            Credential.user_id == current_user.id
        ).all()

        master_password = request.headers.get("X-Master-Password", "")
        
        if not master_password:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Master password required"
            )

        salt = base64.b64decode(current_user.encryption_key_salt)
        encryption_key = derive_encryption_key(master_password, salt)

        result = []
        for cred in credentials:
            try:
                decrypted_password = decrypt_password(cred.encrypted_password, encryption_key)
                result.append(CredentialResponse(
                    id=cred.id,
                    site=cred.site,
                    username=cred.username,
                    password=decrypted_password,
                    created_at=cred.created_at,
                    updated_at=cred.updated_at
                ))
            except Exception:
                continue
        
        return result

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve credentials"
        )


@router.delete("/{credential_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_credential(
    credential_id: int,
    csrf_token: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        verify_csrf_token(csrf_token, current_user.id, db)

        credential = db.query(Credential).filter(
            Credential.id == credential_id,
            Credential.user_id == current_user.id
        ).first()

        if not credential:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Credential not found"
            )

        db.delete(credential)
        db.commit()

        logger.info(f"Credential deleted by user {current_user.email}")

        return Response(status_code=status.HTTP_204_NO_CONTENT)

    except HTTPException:
        raise
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete credential"
        )