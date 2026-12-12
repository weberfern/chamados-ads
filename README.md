# API de Chamados de Suporte — Semana 04

## 1. Identificação do Estudante
- **Nome completo:** Weber Fernandes da Silva
- **Matrícula:** 2025019356
- **Disciplina:** [ADS0021] Programação para Web
- **Entrega:** Tag `semana-04`

## 2. Objetivo do Projeto
Evoluir a API Web em Python com Flask para persistir todas as operações do CRUD de chamados (`POST`, `GET`, `PUT` e `DELETE`) em banco de dados **SQLite**, utilizando consultas SQL parametrizadas com `?`, validação de entrada, documentação interativa com **Flasgger (Swagger 2.0)** e registro dos testes de persistência em `TESTES.md`.

## 3. Requisitos e Instalação das Dependências
- Python 3.12+
- Gerenciador de pacotes `uv`

Primeiro instale o `uv`:

```bash
pip install uv
```

Na raiz do repositório, crie o ambiente virtual e instale exatamente as versões travadas em `uv.lock`:

```bash
uv sync --locked
```

## 4. Como Inicializar o Banco de Dados
Execute o comando abaixo para criar o banco SQLite em `instance/chamados.sqlite` usando `schema.sql` (sem apagar registros de um banco já existente):

```bash
uv run flask --app app init-db
```

## 5. Como Executar a Aplicação
No GitHub Codespaces (ou localmente), inicie o servidor Flask expondo na porta `5000`:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## 6. Documentação Interativa (Swagger / Flasgger)
Com o servidor em execução, acesse:

- **Swagger UI:** `http://localhost:5000/apidocs/`
- **Especificação OpenAPI (Swagger 2.0):** `http://localhost:5000/apispec_1.json`

*(No GitHub Codespaces, basta adicionar `/apidocs/` ao final da URL encaminhada da porta `5000`.)*

## 7. Endpoints Disponíveis

| Método | Rota | Descrição | Status de Retorno |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Verifica se a API está em funcionamento | `200 OK` |
| `POST` | `/chamados` | Cadastra um novo chamado no SQLite com `status` `"aberto"` | `201 Created` ou `400 Bad Request` |
| `GET` | `/chamados` | Lista todos os chamados cadastrados no banco (`[]` quando vazio) | `200 OK` |
| `GET` | `/chamados/{id}` | Consulta um chamado específico pelo identificador | `200 OK` ou `404 Not Found` |
| `PUT` | `/chamados/{id}` | Atualiza os dados de um chamado existente preservando o ID | `200 OK`, `400 Bad Request` ou `404 Not Found` |
| `DELETE` | `/chamados/{id}` | Remove um chamado existente do banco de dados | `204 No Content` ou `404 Not Found` |

## 8. Exemplos de JSON e Testes

### Cadastrar um chamado (`POST /chamados`)
```bash
curl -i -X POST http://localhost:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }'
```

**Resposta esperada (`201 Created` — `Content-Type: application/json`):**
```json
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "status": "aberto"
}
```

### Atualizar um chamado (`PUT /chamados/{id}`)
```bash
curl -i -X PUT http://localhost:5000/chamados/1 \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Impressora sem conexão",
    "descricao": "Cabo de rede substituído.",
    "solicitante": "Ana",
    "prioridade": "alta",
    "status": "em andamento"
  }'
```

**Resposta esperada (`200 OK` — `Content-Type: application/json`):**
```json
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "Cabo de rede substituído.",
  "solicitante": "Ana",
  "prioridade": "alta",
  "status": "em andamento"
}
```

### Remover um chamado (`DELETE /chamados/{id}`)
```bash
curl -i -X DELETE http://localhost:5000/chamados/1
```

**Resposta esperada:**
- Status HTTP: `204 No Content` (sem corpo de resposta).

### Chamado inexistente (`GET`, `PUT` ou `DELETE`)
```json
{
  "mensagem": "Chamado não encontrado"
}
```