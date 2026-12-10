from typing import Optional
from fastapi import FastAPI, Depends, HTTPException, Query
from sqlmodel import SQLModel, Field, Session, create_engine, select

engine = create_engine("sqlite:///westeros.db", connect_args={"check_same_thread": False})
app = FastAPI(title="A Cidadela de Westeros")


class Casa(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nome: str = Field(min_length=1)
    lema: str = Field(min_length=1)
    regiao: str = Field(min_length=1)


class Personagem(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nome: str = Field(min_length=1)
    casa: str = Field(min_length=1)
    titulo: Optional[str] = None
    idade: Optional[int] = Field(default=None, ge=0)
    vivo: bool = True
    casa_id: Optional[int] = Field(default=None, foreign_key="casa.id")


def get_session():
    with Session(engine) as session:
        yield session


@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)


@app.get("/")
def home():
    return {"mensagem": "API da Cidadela de Westeros no ar"}


@app.post("/casas", status_code=201)
def criar_casa(casa: Casa, session: Session = Depends(get_session)):
    casa.id = None
    session.add(casa)
    session.commit()
    session.refresh(casa)
    return casa


@app.get("/casas")
def listar_casas(
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    session: Session = Depends(get_session),
):
    return session.exec(select(Casa).offset(offset).limit(limit)).all()


@app.post("/personagens", status_code=201)
def criar_personagem(personagem: Personagem, session: Session = Depends(get_session)):
    personagem.id = None
    if personagem.casa_id is not None and not session.get(Casa, personagem.casa_id):
        raise HTTPException(status_code=404, detail="Casa não encontrada")
    session.add(personagem)
    session.commit()
    session.refresh(personagem)
    return personagem


@app.get("/personagens")
def listar_personagens(
    casa: Optional[str] = None,
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    session: Session = Depends(get_session),
):
    query = select(Personagem)
    if casa:
        query = query.where(Personagem.casa == casa)
    return session.exec(query.offset(offset).limit(limit)).all()


@app.get("/personagens/{personagem_id}")
def buscar_personagem(personagem_id: int, session: Session = Depends(get_session)):
    personagem = session.get(Personagem, personagem_id)
    if not personagem:
        raise HTTPException(status_code=404, detail="Personagem não encontrado")
    return personagem


@app.put("/personagens/{personagem_id}")
def atualizar_personagem(personagem_id: int, dados: Personagem, session: Session = Depends(get_session)):
    personagem = session.get(Personagem, personagem_id)
    if not personagem:
        raise HTTPException(status_code=404, detail="Personagem não encontrado")
    if dados.casa_id is not None and not session.get(Casa, dados.casa_id):
        raise HTTPException(status_code=404, detail="Casa não encontrada")

    personagem.nome = dados.nome
    personagem.casa = dados.casa
    personagem.titulo = dados.titulo
    personagem.idade = dados.idade
    personagem.vivo = dados.vivo
    personagem.casa_id = dados.casa_id

    session.add(personagem)
    session.commit()
    session.refresh(personagem)
    return personagem


@app.delete("/personagens/{personagem_id}", status_code=204)
def deletar_personagem(personagem_id: int, session: Session = Depends(get_session)):
    personagem = session.get(Personagem, personagem_id)
    if not personagem:
        raise HTTPException(status_code=404, detail="Personagem não encontrado")
    session.delete(personagem)
    session.commit()