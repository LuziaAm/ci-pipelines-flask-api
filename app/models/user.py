# app/models/user.py
from pydantic import BaseModel, EmailStr

class User(BaseModel):
    """
    Define a estrutura de um usuário com validação de tipos.
    """
    id: int
    name: str
    email: EmailStr  # Pydantic valida automaticamente se é um e-mail válido