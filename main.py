from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, EmailStr, ConfigDict
from typing import List, Optional
from sqlalchemy.orm import Session, joinedload

# Importa o que configuramos no database.py
from database import get_db, UsuarioDB, PerfilDB, engine, Base

# Cria as tabelas automaticamente no MySQL se não existirem
Base.metadata.create_all(bind=engine)

app = FastAPI()

# =========================
# SCHEMAS (Pydantic) - O formato do JSON esperado e retornado
# =========================

# Schema para criação do Perfil de forma aninhada
class PerfilCreate(BaseModel):
    perfil_nome: str

# Schema para criação do Usuário (Recebe o perfil junto)
class UsuarioCreate(BaseModel):
    nome: str
    email: EmailStr
    senha: str
    perfil: PerfilCreate # 📌 REGRA: Permitir criar perfil junto

# Schema de Resposta do Perfil
class PerfilResponse(BaseModel):
    id: int
    perfil_nome: str
    model_config = ConfigDict(from_attributes=True)

# Schema de Resposta do Usuário (Traz os dados do perfil junto)
class UsuarioResponse(BaseModel):
    id: int
    nome: str
    email: EmailStr
    senha: str
    id_perfil: int
    perfil: Optional[PerfilResponse] # 📌 REGRA: Trazer dados do perfil
    model_config = ConfigDict(from_attributes=True)

class UsuarioList(BaseModel):
    mensagem: str
    users: List[UsuarioResponse]


# =========================
# ROTAS CRUD
# =========================

# 1. CREATE
@app.post("/api/usuarios", status_code=201)
def criar_usuario(usuario: UsuarioCreate, db: Session = Depends(get_db)):
    
    # 📌 REGRA: Não permitir email duplicado
    email_existente = db.query(UsuarioDB).filter(UsuarioDB.email == usuario.email).first()
    if email_existente:
        raise HTTPException(status_code=400, detail="Email já cadastrado")

    # 📌 REGRA: Criação aninhada usando SQLAlchemy
    # O SQLAlchemy lida com a inserção na tabela perfis, pega o ID gerado, 
    # e insere na tabela usuarios na mesma transação!
    novo_perfil = PerfilDB(perfil_nome=usuario.perfil.perfil_nome)
    
    novo_usuario = UsuarioDB(
        nome=usuario.nome,
        email=usuario.email,
        senha=usuario.senha,
        perfil=novo_perfil 
    )
    
    db.add(novo_usuario)
    db.commit()
    db.refresh(novo_usuario)

    return {
        "mensagem": "Usuário cadastrado com sucesso",
        "user": novo_usuario
    }

# 2. READ (Listar Todos)
@app.get("/api/usuarios", response_model=UsuarioList)
def listar_usuarios(db: Session = Depends(get_db)):
    # O 'joinedload' atua como um LEFT JOIN, trazendo o usuário e seu perfil de uma vez
    usuarios = db.query(UsuarioDB).options(joinedload(UsuarioDB.perfil)).all()

    return {
        "mensagem": "Usuários encontrados com sucesso",
        "users": usuarios
    }

# 3. READ (Buscar por ID)
@app.get("/api/usuarios/{id}", response_model=UsuarioResponse)
def buscar_usuario(id: int, db: Session = Depends(get_db)):
    usuario = db.query(UsuarioDB).options(joinedload(UsuarioDB.perfil)).filter(UsuarioDB.id == id).first()
    
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
        
    return usuario

# 4. UPDATE
@app.put("/api/usuarios/{id}")
def atualizar_usuario(id: int, dados: UsuarioCreate, db: Session = Depends(get_db)):
    usuario = db.query(UsuarioDB).filter(UsuarioDB.id == id).first()

    if not usuario:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    # Atualiza os dados do usuário
    usuario.nome = dados.nome
    usuario.email = dados.email
    usuario.senha = dados.senha

    # Atualiza o perfil aninhado
    if usuario.perfil:
        usuario.perfil.perfil_nome = dados.perfil.perfil_nome

    db.commit()
    db.refresh(usuario)

    return {
        "mensagem": "Usuário atualizado com sucesso",
        "user": usuario
    }

# 5. DELETE
@app.delete("/api/usuarios/{id}")
def deletar_usuario(id: int, db: Session = Depends(get_db)):
    usuario = db.query(UsuarioDB).filter(UsuarioDB.id == id).first()

    if not usuario:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    # Como configuramos cascade="all, delete-orphan", deletar o usuário deletará o perfil
    db.delete(usuario)
    db.commit()

    return {"mensagem": "Usuário removido com sucesso"}