# Registro de Testes Manuais — API de Chamados (Semana 04 — SQLite)

- **Estudante:** Weber Fernandes da Silva
- **Matrícula:** 2025019356
- **Disciplina:** [ADS0021] Programação para Web (UFCA)
- **Ambiente de teste:** Swagger UI (`/apidocs/`) com banco SQLite inicializado via `uv run flask --app app init-db`

> **Observação:** Os IDs abaixo correspondem aos valores retornados pela API durante a execução dos testes (sem pressupor que a numeração sempre iniciará em `1`).

---

## Teste 1 — Listagem inicial
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200 OK` e array JSON (vazio `[]` em banco recém-criado).
- **Status e resultado observados:** HTTP `200 OK`
  ```json
  []
  ```
- **Resultado:** Sucesso

---

## Teste 2 — Cadastro de dois chamados e persistência após reiniciar a API

### 2.1. Cadastro do primeiro chamado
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
- **Resultado esperado:** HTTP `201 Created`, ID gerado pelo SQLite e `status` inicial `"aberto"`.
- **Status e resultado observados:** HTTP `201 Created` (ID retornado: `1`)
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

### 2.2. Cadastro do segundo chamado (para validar isolamento entre registros)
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
- **Resultado esperado:** HTTP `201 Created`, ID distinto e `status` inicial `"aberto"`.
- **Status e resultado observados:** HTTP `201 Created` (ID retornado: `2`)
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

### 2.3. Reinício da API e consulta do registro cadastrado
- **Ação executada:** Servidor Flask encerrado (`Ctrl + C`) e iniciado novamente (`uv run flask --app app run --host=0.0.0.0 --port=5000`).
- **Operação executada:** `GET /chamados/1`
- **Resultado esperado:** HTTP `200 OK` com os dados do chamado persistidos no SQLite.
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

---

## Teste 3 — Atualização, isolamento de registros e persistência após reiniciar a API

### 3.1. Atualização do primeiro chamado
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
- **Resultado esperado:** HTTP `200 OK`, preservando o ID `1` e retornando os campos atualizados.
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

### 3.2. Reinício da API e conferência dos dois chamados
- **Ação executada:** Servidor Flask encerrado (`Ctrl + C`) e iniciado novamente.
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200 OK`, com o chamado `1` contendo os dados atualizados e o chamado `2` preservado sem alterações.
- **Status e resultado observados:** HTTP `200 OK`
  ```json
  [
    {
      "id": 1,
      "titulo": "Impressora sem conexão",
      "descricao": "Cabo de rede substituído, aguardando teste.",
      "solicitante": "Ana",
      "prioridade": "alta",
      "status": "em andamento"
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

## Teste 4 — Exclusão, isolamento de registros e persistência após reiniciar a API

### 4.1. Exclusão do primeiro chamado
- **Operação executada:** `DELETE /chamados/1`
- **Resultado esperado:** HTTP `204 No Content`, sem corpo de resposta.
- **Status e resultado observados:** HTTP `204 No Content` (corpo vazio).
- **Resultado:** Sucesso

### 4.2. Reinício da API e consulta ao chamado excluído
- **Ação executada:** Servidor Flask encerrado (`Ctrl + C`) e iniciado novamente.
- **Operação executada:** `GET /chamados/1`
- **Resultado esperado:** HTTP `404 Not Found` com mensagem JSON informando que o chamado não foi encontrado.
- **Status e resultado observados:** HTTP `404 Not Found`
  ```json
  {
    "mensagem": "Chamado não encontrado"
  }
  ```
- **Resultado:** Sucesso

### 4.3. Verificação de que o outro chamado permanece intacto
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200 OK` retornando apenas o chamado `2`, sem alterações.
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

## Teste 5 — Consulta, atualização e exclusão de ID inexistente

### 5.1. Consulta de ID inexistente
- **Operação executada:** `GET /chamados/999`
- **Resultado esperado:** HTTP `404 Not Found` com mensagem JSON.
- **Status e resultado observados:** HTTP `404 Not Found`
  ```json
  {
    "mensagem": "Chamado não encontrado"
  }
  ```
- **Resultado:** Sucesso

### 5.2. Atualização de ID inexistente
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

### 5.3. Exclusão de ID inexistente
- **Operação executada:** `DELETE /chamados/999`
- **Resultado esperado:** HTTP `404 Not Found`, sem alterar os registros existentes.
- **Status e resultado observados:** HTTP `404 Not Found`
  ```json
  {
    "mensagem": "Chamado não encontrado"
  }
  ```
- **Resultado:** Sucesso