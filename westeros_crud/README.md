# API - A Cidadela de Westeros

API REST desenvolvida em Python com **FastAPI** e **SQLModel** (SQLite) para organizar os registros dos personagens e casas de Westeros. Permite cadastrar, listar, filtrar, paginar, atualizar e remover registros, com validação de dados e testes automatizados.

---

## Tecnologias Utilizadas

- Python 3
- FastAPI
- SQLModel (SQLite)
- Uvicorn
- Pytest & HTTPX

---

## Como Instalar e Rodar

1. Clone o repositório e acesse a pasta do projeto:
```bash
git clone <URL_DO_SEU_REPOSITORIO>
cd westeros_crud
```

2. Crie e ative o ambiente virtual:
```powershell
python -m venv venv
.\venv\Scripts\Activate
```

3. Instale as dependências:
```powershell
pip install -r requirements.txt
```

4. Inicie o servidor:
```powershell
python -m uvicorn main:app --reload
```

5. Acesse a documentação interativa (Swagger) no navegador:
- `http://127.0.0.1:8000/docs`

6. Para executar os testes automatizados:
```powershell
pytest -v
```

---

## Endpoints da API

| Método | Rota | Descrição | Status Esperado |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Verifica se a API está no ar | `200` |
| `POST` | `/casas` | Cadastra uma nova casa (`nome`, `lema`, `regiao`) | `201` |
| `GET` | `/casas` | Lista casas cadastradas (`offset` e `limit`) | `200` |
| `POST` | `/personagens` | Cadastra um personagem (valida campos obrigatórios e `idade >= 0`) | `201` / `422` |
| `GET` | `/personagens` | Lista personagens (filtro opcional `?casa=Stark` e paginação `offset`/`limit`) | `200` |
| `GET` | `/personagens/{personagem_id}` | Busca um personagem específico pelo ID | `200` / `404` |
| `PUT` | `/personagens/{personagem_id}` | Atualiza os dados de um personagem | `200` / `404` |
| `DELETE` | `/personagens/{personagem_id}` | Remove um personagem pelo ID | `204` / `404` |

### Exemplo de JSON (`POST /personagens`)

```json
{
  "nome": "Arya Stark",
  "casa": "Stark",
  "titulo": "Ninguém",
  "idade": 18,
  "vivo": true,
  "casa_id": null
}
```

---

## Evidências de Teste (`/docs`)

### 1. Visão Geral das Rotas no Swagger
![Visão Geral Swagger](prints/Feito_1.png)

### 2. Cadastro de Casa (`POST /casas` -> `201`)
![Cadastro de Casa - Payload](prints/Feito_2.1.png)

### 3. Cadastro de Personagem e Validação (`POST /personagens` -> `201` / `422`)
![Cadastro de Personagem - Request](prints/Feito_2.png)
![Cadastro de Personagem - Response 201](prints/Feito_2.2.png)
![Validação de Dados - Schema 422](prints/Feito_3.png)
![Validação de Dados - Detalhe](prints/Feito_3.1.png)

### 4. Atualização de Personagem (`PUT /personagens/{id}` -> `200`)
![Atualização de Personagem - Request](prints/Feito_4.png)
![Atualização de Personagem - Response 200](prints/Feito_2.3.png)

### 5. Remoção de Personagem (`DELETE /personagens/{id}` -> `204`)
![Remoção de Personagem - Request](prints/Feito_5.png)
![Remoção de Personagem - Execução](prints/Feito_6.png)
![Remoção de Personagem - Response 204](prints/Feito_2.4.png)
![Remoção de Personagem - Headers 204](prints/Feito_6.1.png)
![Remoção de Personagem - Schema](prints/Feito_6.2.png)