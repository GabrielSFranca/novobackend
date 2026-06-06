import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# Carrega as variáveis do arquivo .env para o ambiente do sistema
load_dotenv()

# Captura cada variável de ambiente de forma segura
USER = os.getenv("USER")
PW = os.getenv("PASSWORD")
NAME = os.getenv("NAME")
HOST = os.getenv("HOST")
PORT = os.getenv("PORT")

# -------------------------------------------------------------------------
# String de conexão com o PostgreSQL
# Formato: postgresql://<usuário>:<senha>@<host>:<porta>/<nome_do_banco>
# Em produção, use uma variável de ambiente para não expor credenciais.
# -----------------------------------------------------------------------
# Monta a string de conexão dinamicamente
DATABASE_URL = f"postgresql://{USER}:{PW}@{HOST}:{PORT}/{NAME}"

engine = create_engine(DATABASE_URL)

SessionLocal=sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

class Base(DeclarativeBase):
    pass


def init_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

