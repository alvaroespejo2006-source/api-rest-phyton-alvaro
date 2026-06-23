from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from core.database import get_db
from schemas.user import UserCreate, UserOut, Token
from service.auth_service import AuthService
from core.security import create_access_token
import traceback
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def registrar(usuario: UserCreate, db: Session = Depends(get_db)):
    auth_service = AuthService(db)
    try:
        return auth_service.registrar_usuario(usuario)
    except Exception as e:
        logger.error("Error en registrar usuario: %s", e)
        traceback.print_exc()
        raise

@router.post("/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    auth_service = AuthService(db)
    usuario = auth_service.autenticar_usuario(form_data.username, form_data.password)
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales de acceso incorrectas.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = create_access_token(data={"sub": usuario.email})
    return {"access_token": access_token, "token_type": "bearer"}