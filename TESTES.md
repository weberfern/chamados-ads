# Registro de Testes Manuais — API de Chamados (Semana 03)

- **Estudante:** Weber Fernandes da Silva
- **Matrícula:** 2025019356
- **Disciplina:** [ADS0021] Programação para Web
- **Ambiente de teste:** Swagger UI (`/apidocs/`) com servidor Flask recém-iniciado

---

## Passo 1 — Listar sem registros
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200 OK` e array vazio (`[]`).
- **Status e resultado observados:** HTTP `200 OK`
  ```json
  []
  ```
- **Resultado:** Sucesso

---

## Passo 2 — Cadastrar dois chamados diferentes

### 2.1. Primeiro chamado
- **Operação executada:** `POST /chamados`
- **JSON enviado:**
  ```json
  {
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }
  ```
- **Resultado esperado:** HTTP `201 Created`, com ID único e `status` inicial `"aberto"`.
- **Status e resultado observados:** HTTP `201 Created`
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
- **Resultado:** Sucesso

### 2.2. Segundo chamado
- **Operação executada:** `POST /chamados`
- **JSON enviado:**
  ```json
  {
    "titulo": "Sem acesso ao sistema",
    "descricao": "Usuário não consegue autenticar no portal interno.",
    "solicitante": "Carlos",
    "prioridade": "alta"
  }
  ```
- **Resultado esperado:** HTTP `201 Created`, com ID distinto do primeiro e `status` inicial `"aberto"`.
- **Status e resultado observados:** HTTP `201 Created`
  ```json
  {
    "id": 2,
    "titulo": "Sem acesso ao sistema",
    "descricao": "Usuário não consegue autenticar no portal interno.",
    "solicitante": "Carlos",
    "prioridade": "alta",
    "status": "aberto"
  }
  ```
- **Resultado:** Sucesso

---

## Passo 3 — Listar os chamados
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200 OK` com os dois registros cadastrados.
- **Status e resultado observados:** HTTP `200 OK`
  ```json
  [
    {
      "id": 1,
      "titulo": "Impressora sem conexão",
      "descricao": "A impressora do laboratório não aparece na rede.",
      "solicitante": "Ana",
      "prioridade": "media",
      "status": "aberto"
    },
    {
      "id": 2,
      "titulo": "Sem acesso ao sistema",
      "descricao": "Usuário não consegue autenticar no portal interno.",
      "solicitante": "Carlos",
      "prioridade": "alta",
      "status": "aberto"
    }
  ]
  ```
- **Resultado:** Sucesso

---

## Passo 4 — Consultar cada chamado pelo ID

### 4.1. Consulta do chamado ID `1`
- **Operação executada:** `GET /chamados/1`
- **Resultado esperado:** HTTP `200 OK` e os dados correspondentes ao chamado `1`.
- **Status e resultado observados:** HTTP `200 OK`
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
- **Resultado:** Sucesso

### 4.2. Consulta do chamado ID `2`
- **Operação executada:** `GET /chamados/2`
- **Resultado esperado:** HTTP `200 OK` e os dados correspondentes ao chamado `2`.
- **Status e resultado observados:** HTTP `200 OK`
  ```json
  {
    "id": 2,
    "titulo": "Sem acesso ao sistema",
    "descricao": "Usuário não consegue autenticar no portal interno.",
    "solicitante": "Carlos",
    "prioridade": "alta",
    "status": "aberto"
  }
  ```
- **Resultado:** Sucesso

---

## Passo 5 — Atualizar o primeiro chamado
- **Operação executada:** `PUT /chamados/1`
- **JSON enviado:**
  ```json
  {
    "titulo": "Impressora sem conexão",
    "descricao": "Cabo de rede substituído, aguardando teste.",
    "solicitante": "Ana",
    "prioridade": "alta",
    "status": "em andamento"
  }
  ```
- **Resultado esperado:** HTTP `200 OK`, preservando o mesmo ID (`1`) e retornando os campos atualizados.
- **Status e resultado observados:** HTTP `200 OK`
  ```json
  {
    "id": 1,
    "titulo": "Impressora sem conexão",
    "descricao": "Cabo de rede substituído, aguardando teste.",
    "solicitante": "Ana",
    "prioridade": "alta",
    "status": "em andamento"
  }
  ```
- **Resultado:** Sucesso

---

## Passo 6 — Consultar os dois chamados novamente

### 6.1. Consulta do chamado ID `1`
- **Operação executada:** `GET /chamados/1`
- **Resultado esperado:** HTTP `200 OK` com o primeiro chamado atualizado.
- **Status e resultado observados:** HTTP `200 OK`
  ```json
  {
    "id": 1,
    "titulo": "Impressora sem conexão",
    "descricao": "Cabo de rede substituído, aguardando teste.",
    "solicitante": "Ana",
    "prioridade": "alta",
    "status": "em andamento"
  }
  ```
- **Resultado:** Sucesso

### 6.2. Consulta do chamado ID `2`
- **Operação executada:** `GET /chamados/2`
- **Resultado esperado:** HTTP `200 OK` com o segundo chamado preservado sem alterações.
- **Status e resultado observados:** HTTP `200 OK`
  ```json
  {
    "id": 2,
    "titulo": "Sem acesso ao sistema",
    "descricao": "Usuário não consegue autenticar no portal interno.",
    "solicitante": "Carlos",
    "prioridade": "alta",
    "status": "aberto"
  }
  ```
- **Resultado:** Sucesso

---

## Passo 7 — Excluir o primeiro chamado
- **Operação executada:** `DELETE /chamados/1`
- **Resultado esperado:** HTTP `204 No Content`, sem corpo de resposta.
- **Status e resultado observados:** HTTP `204 No Content` (corpo vazio).
- **Resultado:** Sucesso

---

## Passo 8 — Consultar o chamado excluído
- **Operação executada:** `GET /chamados/1`
- **Resultado esperado:** HTTP `404 Not Found` e mensagem JSON informando que o chamado não foi encontrado.
- **Status e resultado observados:** HTTP `404 Not Found`
  ```json
  {
    "mensagem": "Chamado não encontrado"
  }
  ```
- **Resultado:** Sucesso

---

## Passo 9 — Listar novamente
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200 OK` retornando apenas o segundo chamado.
- **Status e resultado observados:** HTTP `200 OK`
  ```json
  [
    {
      "id": 2,
      "titulo": "Sem acesso ao sistema",
      "descricao": "Usuário não consegue autenticar no portal interno.",
      "solicitante": "Carlos",
      "prioridade": "alta",
      "status": "aberto"
    }
  ]
  ```
- **Resultado:** Sucesso

---

## Passo 10 — Atualizar e excluir um ID inexistente

### 10.1. Atualização de ID inexistente
- **Operação executada:** `PUT /chamados/999`
- **JSON enviado:**
  ```json
  {
    "titulo": "Teste inexistente",
    "descricao": "Tentativa de atualização em ID não cadastrado.",
    "solicitante": "Ana",
    "prioridade": "baixa",
    "status": "aberto"
  }
  ```
- **Resultado esperado:** HTTP `404 Not Found`, sem alterar os registros existentes.
- **Status e resultado observados:** HTTP `404 Not Found`
  ```json
  {
    "mensagem": "Chamado não encontrado"
  }
  ```
- **Resultado:** Sucesso

### 10.2. Exclusão de ID inexistente
- **Operação executada:** `DELETE /chamados/999`
- **Resultado esperado:** HTTP `404 Not Found`, sem alterar os registros existentes.
- **Status e resultado observados:** HTTP `404 Not Found`
  ```json
  {
    "mensagem": "Chamado não encontrado"
  }
  ```
- **Resultado:** Sucesso