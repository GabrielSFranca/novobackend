from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.models.database import SessionLocal
from src.models.produto import ProdCreate, ProdResponse, ProdUpdate
from src.services.produto_service import ProdutoService

router = APIRouter(prefix="/produtos", tags=["Produtos"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=ProdResponse, status_code=status.HTTP_201_CREATED)
def criar_produto(dados: ProdCreate, db: Session = Depends(get_db)):
    service = ProdutoService(db)
    try:
        return service.criar(dados)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/{produto_id}", response_model=ProdResponse)
def obter_produto(produto_id: int, db: Session = Depends(get_db)):
    service = ProdutoService(db)
    try:
        return service.obter_por_id(produto_id)
    except LookupError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

@router.get("/", response_model=List[ProdResponse])
def listar_produtos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    service = ProdutoService(db)
    return service.obter_todos(skip=skip, limit=limit)

@router.put("/{produto_id}", response_model=ProdResponse)
def atualizar_produto(produto_id: int, dados: ProdUpdate, db: Session = Depends(get_db)):
    service = ProdutoService(db)
    try:
        return service.atualizar(produto_id, dados)
    except LookupError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.delete("/{produto_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_produto(produto_id: int, db: Session = Depends(get_db)):
    service = ProdutoService(db)
    try:
        service.deletar(produto_id)
    except LookupError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))