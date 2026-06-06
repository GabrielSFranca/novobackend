from sqlalchemy import String, Numeric, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column
from typing import Optional
from datetime import datetime
from pydantic import BaseModel
from .database import Base

# ==========================================
# MODELO SQLALCHEMY 2.0 (Banco de Dados)
# ==========================================
class Produto(Base):
    __tablename__ = "produtos"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, index=True)
    nome: Mapped[str] = mapped_column(String(100))
    descricao: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    preco: Mapped[float] = mapped_column(Numeric(10, 2))
    quantidade: Mapped[int] = mapped_column()
    
    # func.now() diz para o banco de dados preencher a data automaticamente
    data: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

# ==========================================
# SCHEMAS PYDANTIC (Validação de Entrada/Saída)
# ==========================================
class ProdCreate(BaseModel):
    nome: str
    descricao: Optional[str] = None
    preco: float
    quantidade: int
    
    
class ProdUpdate(BaseModel):
    nome: Optional[str] = None
    descricao: Optional[str] = None
    preco: Optional[float] = None
    quantidade: Optional[int] = None

class ProdResponse(BaseModel):
    id: int
    nome: str
    descricao: Optional[str]
    preco: float
    quantidade: int
    data: datetime

    class Config:
        from_attributes = True  # Permite que o Pydantic leia direto do SQLAlchemy 2.0