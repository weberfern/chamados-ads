# API de Chamados de Suporte — Semana 03

## 1. Identificação do Estudante
- **Nome completo:** Weber Fernandes da Silva
- **Matrícula:** 2025019356
- **Disciplina:** [ADS0021] Programação para Web
- **Entrega:** Tag `semana-03`

## 2. Objetivo do Projeto
Evoluir a API Web em Python com Flask para completar as operações de CRUD em memória, implementando a **atualização (`PUT`)** e a **remoção (`DELETE`)** de chamados por identificador, além de adicionar **documentação interativa com Swagger (Flasgger)** para todas as rotas da aplicação e registrar os testes manuais em `TESTES.md`.

## 3. Como Instalar as Dependências
Primeiro instale o `uv`:

```bash
pip install uv
```

Com o `uv` instalado e na raiz do repositório, execute o comando abaixo para criar o ambiente virtual e instalar exatamente as versões travadas em `uv.lock` (incluindo `flask` e `flasgger`):

```bash
uv sync --locked
```

Caso precise adicionar o `flasgger` manualmente ao projeto:

```bash
uv add flasgger
```

## 4. Como Executar a Aplicação
No GitHub Codespaces, inicie o servidor Flask expondo na porta `5000`:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## 5. Documentação Interativa (Swagger / Flasgger)
Com o servidor em execução, acesse a interface do Swagger UI no navegador:

- **Swagger UI:** `http://localhost:5000/apidocs`
- **Especificação OpenAPI (Swagger 2.0):** `http://localhost:5000/apispec_1.json`

*(No GitHub Codespaces, basta adicionar `/apidocs` ao final da URL encaminhada da porta `5000`.)*

## 6. Endpoints Disponíveis

| Método | Rota | Descrição | Status de Retorno |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Verifica se a API está em funcionamento | `200 OK` |
| `POST` | `/chamados` | Cadastra um novo chamado em memória com `id` único e `status` `"aberto"` | `201 Created` |
| `GET` | `/chamados` | Lista todos os chamados cadastrados (`[]` quando vazio) | `200 OK` |
| `GET` | `/chamados/{id}` | Consulta um chamado específico pelo identificador | `200 OK` ou `404 Not Found` |
| `PUT` | `/chamados/{id}` | Atualiza os dados de um chamado existente pelo identificador | `200 OK` ou `404 Not Found` |
| `DELETE` | `/chamados/{id}` | Remove um chamado existente pelo identificador | `204 No Content` ou `404 Not Found` |

## 7. Exemplos de Uso e Testes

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

### Chamado inexistente (`PUT` ou `DELETE`)
Caso o ID informado não exista, a API retorna `404 Not Found`:
```json
{
  "mensagem": "Chamado não encontrado"
}
```