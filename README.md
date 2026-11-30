# API de Chamados de Suporte — ADS0021

## 1. Identificação do Estudante
- **Nome completo:** Weber Fernandes da Silva
- **Matrícula:** 2025019356
- **Disciplina:** [ADS0021] Programação para Web (UFCA)

## 2. Objetivo do Projeto
Desenvolver de forma incremental uma API Web REST em Python com Flask para gerenciamento de chamados de suporte de TI, utilizando `uv` para gerenciamento de ambiente e dependências.

## 3. Como Instalar e Executar

### 3.1. Instalar as dependências
Primeiro instale o `uv` (caso ainda não esteja disponível no ambiente):

```bash
pip install uv
```

Na raiz do repositório, sincronize o ambiente virtual e instale exatamente as versões travadas em `uv.lock`:

```bash
uv sync --locked
```

### 3.2. Executar a aplicação
No GitHub Codespaces, inicie o servidor Flask expondo na porta `5000`:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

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