import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool
from main import app, get_session


@pytest.fixture(name="client")
def client_fixture():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)

    def get_session_override():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = get_session_override
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()


def test_crud_completo_e_validacoes(client: TestClient):
    # 1. Cadastro válido (201)
    resp = client.post(
        "/personagens",
        json={
            "nome": "Arya Stark",
            "casa": "Stark",
            "titulo": "Ninguém",
            "idade": 18,
            "vivo": True,
        },
    )
    assert resp.status_code == 201
    dados = resp.json()
    assert dados["id"] == 1
    assert dados["nome"] == "Arya Stark"

    # 2. Validação idade negativa (422)
    resp_invalido = client.post(
        "/personagens",
        json={"nome": "Jon Snow", "casa": "Stark", "idade": -5},
    )
    assert resp_invalido.status_code == 422

    # 3. Listagem com filtro ?casa=Stark (200)
    resp_lista = client.get("/personagens?casa=Stark")
    assert resp_lista.status_code == 200
    assert len(resp_lista.json()) == 1

    # 4. Busca por ID e 404
    assert client.get("/personagens/1").status_code == 200
    assert client.get("/personagens/999").status_code == 404

    # 5. Atualização PUT (200)
    resp_put = client.put("/personagens/1", json={"idade": 19})
    assert resp_put.status_code == 200
    assert resp_put.json()["idade"] == 19

    # 6. Remoção DELETE (204)
    assert client.delete("/personagens/1").status_code == 204
    assert client.get("/personagens/1").status_code == 404