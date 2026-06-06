from sqlalchemy.orm import Session
from passlib.context import CryptContext
from src.repositories.usuario_repository import UsuarioRepository
from src.models.usuario import Usuario, UsrCreate

# Contexto de criptografia: define bcrypt como algoritmo de hash para senhas.
# bcrypt é a escolha padrão da indústria — resistente a ataques de força bruta.
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class UsuarioService:
    """
    Contém toda a lógica de negócio relacionada ao gerenciamento de usuários.
    Recebe a sessão de banco via construtor e instancia o Repository internamente.
    """
    
    def __init__(self, db: Session):
        self.repo = UsuarioRepository(db)
        
    def _hash_senha(self, senha):
        """
        Gera um hash bcrypt da senha em texto puro.
        O hash inclui um 'salt' aleatório, então dois hashes da mesma
        senha serão DIFERENTES — isso é o comportamento correto e seguro.
        """
        return pwd_context.hash(senha)
    
    def obter_todos_usuarios(self, skip: int = 0, limit: int = 100):
        """
        Retorna a lista paginada de todos os usuários.

        Args:
            skip:  registros a pular (para paginação).
            limit: máximo de registros retornados.
        """
        return self.repo.get_all(skip=skip, limit=limit)
    
    
    def obter_usuario_por_id(self, id: int) -> Usuario:
        """
        Busca um usuário pelo ID.

        Args:
            usuario_id: o ID numérico do usuário.

        Raises:
            LookupError: se nenhum usuário com esse ID existir.

        Returns:
            O objeto Usuario encontrado.
        """
        usr = self.repo.get_by_id(id)
        if not usr:
            raise LookupError(
                f"Usuário com ID {id} não encontrado."
            )
        return usr

    def criar(self, dados):
        """
        Cria um novo usuário após aplicar as regras de negócio:
          1. Verifica se o e-mail já está cadastrado.
          2. Faz o hash da senha antes de salvar.

        Args:
            dados: schema Pydantic com nome, email e senha em texto puro.

        Raises:
            ValueError: se o e-mail já estiver cadastrado no sistema.

        Returns:
            O objeto Usuario recém-criado e persistido no banco.
        """
        # Regra de negócio 1: e-mail deve ser único no sistema
        if self.repo.get_by_email(dados.email):
            raise ValueError(
                f"O e-mail '{dados.email}' já está cadastrado. "
                "Utilize outro e-mail ou faça login."
            )

        # Regra de negócio 2: nunca salvar senha em texto puro
        senha_hash = self._hash_senha(dados.senha)

        # Monta o objeto ORM com os dados validados
        novo = Usuario(
            nome=dados.nome,
            email=dados.email,
            senha=senha_hash       # Somente o hash vai para o banco
        )

        return self.repo.create(novo)