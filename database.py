from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import sessionmaker, declarative_base, relationship

# String de conexão com o seu banco MySQL local
SQLALCHEMY_DATABASE_URL = "mysql+mysqlconnector://root:root@localhost/db_api_2026"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# =========================
# MODELOS DO BANCO DE DADOS (SQLAlchemy)
# =========================

class PerfilDB(Base):
    __tablename__ = "perfis"

    id = Column(Integer, primary_key=True, index=True)
    perfil_nome = Column(String(255))

    # Relação reversa (1 para 1)
    usuario = relationship("UsuarioDB", back_populates="perfil", uselist=False)

class UsuarioDB(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    senha = Column(String(255), nullable=False)
    
    # Chave Estrangeira (O 'unique=True' é o que garante a regra 1 para 1)
    id_perfil = Column(Integer, ForeignKey("perfis.id"), unique=True)

    # Relação com a tabela Perfil (Cascade deleta o perfil se o usuário for deletado)
    perfil = relationship("PerfilDB", back_populates="usuario", cascade="all, delete-orphan", single_parent=True)

# Dependência para injeção do banco nas rotas
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()