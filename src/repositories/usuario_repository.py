''' 
src/repositories/usuarioRepository.py

Camada de Repository para o recurso Usuário.

Responsabilidade ÚNICA: executar operações SQL no banco de dados.
Não contém regras de negócio. Não sabe por que está salvando ou deletando,
apenas COMO fazer isso de forma correta.
'''

from src.models.usuario import Usuario

from sqlalchemy.exc import(
    SQLAlchemyError,
    IntegrityError,
    OperationalError
)


class UsuarioRepository:
    
    def __init__(self, DBSessionLocal):
        self.SesLoc=DBSessionLocal()
    

    # ------------------------------------------------------------------
    # LEITURA (geralmente sem try/except — erros de leitura são raros
    # e o SQLAlchemy retorna None para .first() se não encontrar)
    # ------------------------------------------------------------------

    def get_by_id(self, id):
        """
        Retorna None se não encontrar — sem exceção.
        A decisão de "não encontrar é um erro?" pertence ao Service, não aqui.
        """
        
        with self.SesLoc() as db:
            try:
                return (
                db.query(Usuario)
                .filter(Usuario.id == id)
                .first()
            )
            except OperationalError as e:
            # OperationalError geralmente significa banco offline ou timeout
            # logger.error("Falha de conexão ao buscar usuário por ID %d: %s", id, e)
                raise   
        

    def get_by_email(self, email: str):
        """Mesma lógica: retorna None se não encontrar."""
        
        with self.SesLoc() as db:
            try:
                return (
                    db.query(Usuario)
                    .filter(Usuario.email == email)
                    .first()
            )
            except OperationalError:
                raise   
        

    def get_all(self, skip: int = 0, limit: int = 100): 
        with self.SesLoc() as db:
            try:
                return (
                    db.query(Usuario)
                    .order_by(Usuario.id)
                    .offset(skip)
                    .limit(limit)
                    .all()
                )
            except OperationalError:
                raise  

    # ------------------------------------------------------------------
    # ESCRITA (aqui a necessidade de try/except é mais crítica)
    # ------------------------------------------------------------------
    
    def create(self, usr):
        with self.SesLoc() as db:
            try:
                db.add(usr)
                db.commit()
                db.refresh(usr)
                return usr
            except SQLAlchemyError:
                db.rollback()
                raise
    
    def delete(self, usr):
        with self.SesLoc() as db:
            try:
                db.delete(usr)
                db.commit()
                return True
            except IntegrityError:
                db.rollback()
                raise
            except SQLAlchemyError:
                db.rollback()
                raise
    
def update(self, id: int, usr_data):
    with self.SesLoc() as db:
        try:
            usr = db.query(Usuario).filter(Usuario.id == id).first()
            if not usr:
                return None
            
            # Atualiza apenas os campos fornecidos
            for key, value in usr_data.dict(exclude_unset=True).items():
                setattr(usr, key, value)
            
            db.commit()
            db.refresh(usr)
            return usr
        except SQLAlchemyError:
            db.rollback()
            raise
            



# from sqlalchemy.orm import Session
# from src.models.usuario import Usuario

# def buscar_por_email(db: Session, email: str):
#     """Busca um usuário pelo email para evitar duplicatas."""
#     return db.query(Usuario).filter(Usuario.email == email).first()

# def criar(db: Session, usuario_db: Usuario):
#     """Insere o objeto usuário no banco de dados."""
#     db.add(usuario_db)
#     db.commit()
#     db.refresh(usuario_db) # Atualiza o objeto com o ID gerado pelo banco
#     return usuario_db