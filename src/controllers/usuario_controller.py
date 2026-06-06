from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.models.database import init_db, SessionLocal
from src.models.usuario import UsrCreate, UsrResponse, UsrUpdate
from src.services.usuario_service import UsuarioService

router = APIRouter(prefix="/usuarios", tags=["Usuários"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=UsrResponse, status_code=status.HTTP_201_CREATED)
def criar_usuario(dados: UsrCreate, db: Session = Depends(get_db)):
    service = UsuarioService(db)
    try:
        return service.criar(dados)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/{usuario_id}", response_model=UsrResponse)
def obter_usuario(usuario_id: int, db: Session = Depends(get_db)):
    service = UsuarioService(db)
    try:
        return service.obter_usuario_por_id(usuario_id)
    except LookupError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

@router.get("/", response_model=List[UsrResponse])
def listar_usuarios(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    service = UsuarioService(db)
    return service.obter_todos_usuarios(skip=skip, limit=limit)

@router.put("/{usuario_id}", response_model=UsrResponse)
def atualizar_usuario(usuario_id: int, dados: UsrUpdate, db: Session = Depends(get_db)):
    service = UsuarioService(db)
    try:
        return service.atualizar(usuario_id, dados)
    except LookupError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.delete("/{usuario_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_usuario(usuario_id: int, db: Session = Depends(get_db)):
    service = UsuarioService(db)
    try:
        service.deletar(usuario_id)
    except LookupError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))