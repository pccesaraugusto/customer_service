# Customer Service (FastAPI)

Microserviço RESTful de cadastro de clientes usando FastAPI, SQLAlchemy e SQLite.

Endpoints principais (Swagger disponível em `/docs`):
- POST /clients/         -> criar cliente
- GET  /clients/         -> listar clientes
- GET  /clients/{id}     -> obter cliente por id
- PUT  /clients/{id}     -> atualizar cliente
- DELETE /clients/{id}   -> deletar cliente

Como rodar:

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

A documentação interativa (Swagger UI) ficará em `http://localhost:8000/docs`.

Instalação e testes usando `pyproject.toml`
---------------------------------------

Se preferir instalar o projeto a partir do `pyproject.toml` (recomendado para CI e ambientes com Python 3.11):

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -e .[test]
pytest -q
```

Linux / macOS:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -e .[test]
pytest -q
```

Observação: use Python 3.11 para compatibilidade com as dependências. A execução do CI foi configurada para usar Python 3.11 e instalar as dependências via `pip install -e .[test]`.

Exemplos cURL
-----------

- Criar cliente:

```bash
curl -X POST "http://localhost:8000/clients/" -H "Content-Type: application/json" -d '\
	{"full_name":"João Silva","email":"joao@example.com","phone":"11999999999","address":"Rua A, 123"}'
```

- Listar clientes:

```bash
curl http://localhost:8000/clients/
```

- Obter cliente por id:

```bash
curl http://localhost:8000/clients/1
```

- Atualizar cliente:

```bash
curl -X PUT "http://localhost:8000/clients/1" -H "Content-Type: application/json" -d '{"full_name":"João Atualizado"}'
```

- Deletar cliente:

```bash
curl -X DELETE http://localhost:8000/clients/1
```
