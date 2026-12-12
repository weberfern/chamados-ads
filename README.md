# API de Chamados de Suporte — ADS0021

## 1. Identificação do Estudante
- **Nome completo:** Weber Fernandes da Silva
- **Matrícula:** 2025019356
- **Disciplina:** [ADS0021] Programação para Web (UFCA)

## 2. Objetivo do Projeto
Desenvolver de forma incremental uma API Web REST em Python com Flask para gerenciamento de chamados de suporte de TI, utilizando `uv` para gerenciamento de ambiente e dependências, documentação interativa com Flasgger (Swagger 2.0) e persistência de dados em SQLite.

## 3. Como Instalar e Executar

### 3.1. Instalar as dependências
Primeiro instale o `uv` (caso ainda não esteja disponível no ambiente):

```bash
pip install uv
```

Na raiz do repositório, sincronize o ambiente virtual e instale exatamente as versões travadas em `uv.lock` (incluindo `flask` e `flasgger`):
Na raiz do repositório, sincronize o ambiente virtual e instale exatamente as versões travadas em `uv.lock` (incluindo `flask` e `flasgger`):

```bash
uv sync --locked
```

Caso precise adicionar o `flasgger` manualmente ao projeto:

```bash
uv add flasgger
```

### 3.2. Inicializar o banco de dados SQLite
Execute o comando abaixo para criar o banco em `instance/chamados.sqlite` a partir do arquivo `schema.sql` (utiliza `CREATE TABLE IF NOT EXISTS`, portanto não apaga registros de um banco já inicializado):

```bash
uv run flask --app app init-db
```

### 3.3. Executar a aplicação
No GitHub Codespaces, inicie o servidor Flask expondo na porta `5000`:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

### 3.4. Documentação Interativa (Swagger UI)
Com o servidor em execução, acesse a interface do Flasgger no navegador:

- **Swagger UI:** `http://localhost:5000/apidocs/`
- **Especificação OpenAPI (Swagger 2.0):** `http://localhost:5000/apispec_1.json`

*(No GitHub Codespaces, basta adicionar `/apidocs/` ao final da URL encaminhada da porta `5000`.)*

---

## 4. Evolução do Projeto por Semana

### Semana 01 — Estrutura Inicial da API (`semana-01`)
- **Tag:** [`semana-01`](https://github.com/weberfern/chamados-ads/tree/semana-01)
- **Escopo:** Configuração do projeto Python com Flask e `uv`, definição do `.gitignore` e criação da rota inicial `GET /`.

#### Teste da rota inicial
```bash
curl -i http://localhost:5000/
```

**Resposta esperada (`200 OK` — `Content-Type: application/json`):**
```json
{
  "mensagem": "API de chamados em funcionamento"
}
```

---

### Semana 02 — Cadastro, Listagem e Consulta de Chamados (`semana-02`)
- **Tag:** [`semana-02`](https://github.com/weberfern/chamados-ads/tree/semana-02)
- **Escopo:** Implementação do cadastro, listagem e consulta de chamados por identificador utilizando armazenamento em memória (sem banco de dados nesta etapa).

#### Endpoints disponíveis
| Método | Rota | Descrição | Status de Retorno |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Verifica se a API está em funcionamento | `200 OK` |
| `POST` | `/chamados` | Cadastra um novo chamado com `id` único e `status` `"aberto"` | `201 Created` |
| `GET` | `/chamados` | Lista todos os chamados cadastrados (`[]` quando vazio) | `200 OK` |
| `GET` | `/chamados/{id}` | Consulta um chamado específico pelo identificador | `200 OK` ou `404 Not Found` |

#### Exemplo de cadastro (`POST /chamados`)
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

#### Exemplos de consulta (`GET /chamados` e `GET /chamados/{id}`)
```bash
curl -i http://localhost:5000/chamados
curl -i http://localhost:5000/chamados/1
```

Caso o ID não exista, a API retorna `404 Not Found`:
```json
{
  "mensagem": "Chamado não encontrado"
}
```

---

### Semana 03 — Atualização, Remoção e Documentação Swagger (`semana-03`)
- **Tag:** [`semana-03`](https://github.com/weberfern/chamados-ads/tree/semana-03)
- **Escopo:** Conclusão do CRUD em memória com a implementação das rotas de atualização (`PUT`) e remoção (`DELETE`) de chamados por identificador, documentação interativa de todas as rotas com **Flasgger (Swagger 2.0)** e registro dos testes manuais em [`TESTES.md`](TESTES.md).

#### Novos endpoints implementados
| Método | Rota | Descrição | Status de Retorno |
| :--- | :--- | :--- | :--- |
| `PUT` | `/chamados/{id}` | Atualiza os dados de um chamado existente pelo identificador | `200 OK` ou `404 Not Found` |
| `DELETE` | `/chamados/{id}` | Remove um chamado existente pelo identificador | `204 No Content` ou `404 Not Found` |

#### Exemplo de atualização (`PUT /chamados/{id}`)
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

#### Exemplo de remoção (`DELETE /chamados/{id}`)
```bash
curl -i -X DELETE http://localhost:5000/chamados/1
```

**Resposta esperada:**
- Status HTTP: `204 No Content` (sem corpo de resposta).

Caso o ID informado no `PUT` ou `DELETE` não exista, a API retorna `404 Not Found`:
```json
{
  "mensagem": "Chamado não encontrado"
}
```

---

### Semana 04 — CRUD Persistido em SQLite (`semana-04`)
- **Tag:** [`semana-04`](https://github.com/weberfern/chamados-ads/tree/semana-04)
- **Escopo:** Migração de todas as operações do CRUD (`POST`, `GET`, `PUT` e `DELETE`) para persistência em banco de dados **SQLite** (`db.py` e `schema.sql`), remoção da lista em memória, uso de consultas SQL parametrizadas com `?`, validação de campos obrigatórios, atualização da documentação Flasgger e registro dos testes de persistência após reinício da API em [`TESTES.md`](TESTES.md).

#### Endpoints persistidos em SQLite
| Método | Rota | Descrição | Status de Retorno |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Verifica se a API está em funcionamento | `200 OK` |
| `POST` | `/chamados` | Cadastra um novo chamado no SQLite com `status` `"aberto"` | `201 Created` ou `400 Bad Request` |
| `GET` | `/chamados` | Lista todos os chamados cadastrados no banco (`[]` quando vazio) | `200 OK` |
| `GET` | `/chamados/{id}` | Consulta um chamado específico pelo identificador | `200 OK` ou `404 Not Found` |
| `PUT` | `/chamados/{id}` | Atualiza os dados de um chamado existente preservando o ID | `200 OK`, `400 Bad Request` ou `404 Not Found` |
| `DELETE` | `/chamados/{id}` | Remove um chamado existente do banco de dados | `204 No Content` ou `404 Not Found` |

#### Exemplo de cadastro (`POST /chamados`)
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

#### Exemplo de atualização (`PUT /chamados/{id}`)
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