from sqlalchemy import Column, Integer, String, DateTime, func

from typing import Optional
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr
from .database import Base

class Usuario(Base):
    # alteramos o nome da tabela pela variavel interna da classe Base
    __tablename__="usuarios"
    
    # define 'id' como chave primaria com autoincremento
    id: Mapped[int]=mapped_column(primary_key=True, autoincrement=True)
    
    # define uma coluna de texto obrigatoria
    nome: Mapped[str]=mapped_column(String(100), nullable=False)
    
    email: Mapped[str]=mapped_column(String(100), nullable=False, unique=True)

    senha: Mapped[str]=mapped_column(String(100), nullable=False)
    
    # func.now() diz para o banco de dados preencher a data automaticamente
    data: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    #data cadastro
    

class UsrCreate(BaseModel):
    nome: str
    email: EmailStr
    senha: str
    
    
class UsrUpdate(BaseModel):
    nome: Optional[str] = None
    email: Optional[EmailStr] = None
    senha: Optional[str] = None

class UsrResponse(BaseModel):
    """
    Schema de resposta da API.
    IMPORTANTE: não inclui o campo 'senha' — nunca exponha hashes na API!
    """
    id: int
    nome: str
    email: str
    dataCriacao: datetime

    # Configuração do Pydantic v2: permite ler atributos de objetos SQLAlchemy
    model_config = ConfigDict(from_attributes=True)