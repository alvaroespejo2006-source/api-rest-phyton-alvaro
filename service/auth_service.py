from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.user import User
from schemas.user import UserCreate
from core.security import hash_password, verify_password

class AuthService:
    def __init__(self, db: Session):
        self.db = db

    def registrar_usuario(self, user_in: UserCreate):
        """Aplica reglas de negocio y transforma los datos con hashing antes de persistir."""
        existe_email = self.db.query(User).filter(User.email == user_in.email).first()
        if existe_email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El correo electrónico ya está registrado."
            )

        password_segura = hash_password(user_in.password)
        nuevo_usuario = User(
            username=user_in.username,
            email=user_in.email,
            hashed_password=password_segura
        )
        self.db.add(nuevo_usuario)
        self.db.commit()
        self.db.refresh(nuevo_usuario)
        return nuevo_usuario

    def autenticar_usuario(self, email: str, password_plana: str):
        """Valida las credenciales ingresadas comparando hashes."""
        usuario = self.db.query(User).filter(User.email == email).first()
        if not usuario:
            return False
        if not verify_password(password_plana, usuario.hashed_password):
            return False
        return usuario