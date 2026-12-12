from pathlib import Path
from flask import Flask, request
from flasgger import Swagger
from db import get_db, init_app

app = Flask(__name__)

# Criar pasta instance para salvar o BD
Path(app.instance_path).mkdir(parents=True, exist_ok=True)
app.config["DATABASE"] = Path(app.instance_path) / "chamados.sqlite"
init_app(app)

# Documentação Swagger 2.0 com Flasgger
swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados",
        "version": "0.2",
        "description": "Projeto da disciplina ADS0021 — CRUD persistido em SQLite"
    }
})


def validar_dados(dados, campos):
    if not isinstance(dados, dict):
        return "Envie um objeto JSON"
    for campo in campos:
        valor = dados.get(campo, None)
        if valor is None:
            return f"Campo '{campo}' é obrigatório"
        if not isinstance(valor, str) or not valor.strip():
            return f"Campo '{campo}' é obrigatório e deve ser uma string não vazia"
    return None


@app.get("/")
def inicio():
    """Rota Inicial
    Verifica se a API está em funcionamento.
    ---
    tags:
      - Status
    responses:
      200:
        description: API em funcionamento
    """
    return {
        "mensagem": "API de chamados em funcionamento"
    }, 200


@app.post("/chamados")
def create_chamado():
    """Cadastrar Chamado
    Essa rota cadastra um novo chamado no banco de dados SQLite.
    ---
    tags:
      - Chamados
    parameters:
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitante, prioridade]
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado criado com sucesso
      400:
        description: Dados inválidos ou campos obrigatórios ausentes
    """
    dados = request.get_json(silent=True)

    erro = validar_dados(dados, ["titulo", "descricao", "solicitante", "prioridade"])
    if erro:
        return {"mensagem": erro}, 400

    db = get_db()
    with db:
        cursor = db.execute(
            "INSERT INTO chamados (titulo, descricao, solicitante, prioridade) "
            "VALUES (?, ?, ?, ?)",
            (
                dados["titulo"].strip(),
                dados["descricao"].strip(),
                dados["solicitante"].strip(),
                dados["prioridade"].strip(),
            ),
        )

    chamado = db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (cursor.lastrowid,),
    ).fetchone()

    return dict(chamado), 201


@app.get("/chamados")
def read_chamados():
    """Listar Chamados Cadastrados
    Essa rota lista todos os chamados cadastrados no banco de dados SQLite.
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados cadastrados
        examples:
          application/json:
            - id: 1
              titulo: Impressora sem conexão
              descricao: A impressora do laboratório não aparece na rede.
              solicitante: Ana
              prioridade: media
              status: aberto
    """
    db = get_db()
    linhas = db.execute("SELECT * FROM chamados ORDER BY id").fetchall()
    return [dict(linha) for linha in linhas], 200


@app.get("/chamados/<int:chamado_id>")
def read_chamado_by_id(chamado_id):
    """Obter Chamado pelo ID
    Essa rota retorna o chamado com o ID especificado.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: ID do chamado
    responses:
      200:
        description: Chamado encontrado
      404:
        description: Chamado não encontrado
    """
    db = get_db()
    chamado = db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (chamado_id,),
    ).fetchone()

    if chamado is None:
        return {"mensagem": "Chamado não encontrado"}, 404

    return dict(chamado), 200


@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    """Atualizar Chamado pelo ID
    Essa rota atualiza os dados do chamado com o ID especificado, preservando o ID.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: ID do chamado
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitante, prioridade, status]
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: Cabo de rede substituído.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: alta
            status:
              type: string
              example: em andamento
    responses:
      200:
        description: Chamado atualizado com sucesso
      400:
        description: Dados inválidos ou campos obrigatórios ausentes
      404:
        description: Chamado não encontrado
    """
    dados = request.get_json(silent=True)

    erro = validar_dados(
        dados, ["titulo", "descricao", "solicitante", "prioridade", "status"]
    )
    if erro:
        return {"mensagem": erro}, 400

    db = get_db()
    with db:
        cursor = db.execute(
            "UPDATE chamados "
            "SET titulo = ?, descricao = ?, solicitante = ?, prioridade = ?, status = ? "
            "WHERE id = ?",
            (
                dados["titulo"].strip(),
                dados["descricao"].strip(),
                dados["solicitante"].strip(),
                dados["prioridade"].strip(),
                dados["status"].strip(),
                chamado_id,
            ),
        )

    if cursor.rowcount == 0:
        return {"mensagem": "Chamado não encontrado"}, 404

    chamado = db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (chamado_id,),
    ).fetchone()

    return dict(chamado), 200


@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    """Deletar Chamado pelo ID
    Essa rota remove o chamado com o ID especificado do banco de dados.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: ID do chamado
    responses:
      204:
        description: Chamado removido com sucesso (sem corpo)
      404:
        description: Chamado não encontrado
    """
    db = get_db()
    with db:
        cursor = db.execute(
            "DELETE FROM chamados WHERE id = ?",
            (chamado_id,),
        )

    if cursor.rowcount == 0:
        return {"mensagem": "Chamado não encontrado"}, 404

    return "", 204