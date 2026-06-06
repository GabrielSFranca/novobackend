from sqlalchemy.orm import Session
from src.repositories.produto_repository import ProdutoRepository
from src.models.produto import Produto, ProdutoCreate


class ProdutoService:
    """
    Contém toda a lógica de negócio relacionada ao gerenciamento de usuários.
    Recebe a sessão de banco via construtor e instancia o Repository internamente.
    """
    
    def __init__(self, db: Session):
        self.repo = ProdutoRepository(db)

    def criar(self, dados):
        # 1. Regra de Negócio: Validações básicas de entrada
        if dados.preco < 0:
            raise ValueError("O preço do produto não pode ser negativo.")
        if dados.quantidade < 0:
            raise ValueError("A quantidade não pode ser negativa.")
        # 2. Transforma o schema validado em um modelo de banco de dados
        novo = Produto(
            nome=dados.nome,
            descricao=dados.descricao,
            preco=dados.preco,
            quantidade=dados.quantidade
        )
        
        return self.repo.create(novo)
 