from flask import Flask, request
from flasgger import Swagger

# Criando a aplicação flask, ou seja, nossa API
app = Flask(__name__)

# Criando a interface da documentação da nossa API
swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados",
        "version": "0.1",
        "description": "Projeto da disciplina ADS0021"
    }
})

"""
VARIÁVEIS PARA SALVAR OS DADOS DOS CHAMADOS -- TEMPORÁRIO
"""

chamados = []
proximo_id = 1

"""
ROTAS DA APLICAÇÃO
"""
@app.get("/")
def inicio():
    """Rota Inicial
    Verifica se a API está em funcionamento.
    ---
    responses:
      200:
        description: API em funcionamento
    """
    return {
        "message": "API de chamados em funcionamento"
    }

@app.post("/chamados")
def create_chamado():
    """Cadastrar Chamado
    Essa rota cadastra os chamados na API.
    ---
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
                    example: A impressora não aparece na rede.
                solicitante:
                    type: string
                    example: Ana
                prioridade:
                    type: string
                    example: media
    responses:
      201:
        description: Chamado criado
    """

    #declara as variáveis globais
    global chamados, proximo_id

    #obtém o conteúdo enviado via POST
    chamado = request.get_json()
    #adiciona o ID ao chamado
    chamado["id"] = proximo_id
    #cria os chamados com status aberto
    chamado["status"] = "aberto"

    #adiciona o chamado à lista de chamados
    chamados.append(chamado)
    #incrementa o próximo ID
    proximo_id += 1

    return chamado, 201

@app.get("/chamados")
def read_chamados():
    """Listar Chamados Cadastrados
        Essa rota lista os chamados cadastrados na API.
        ---
        responses:
          200:
            description: Lista de chamados cadastrados
            examples:
              application/json:
                - id: 1
                  titulo: Impressora sem conexão
                  descricao: A impressora não aparece na rede.
                  solicitante: Ana
                  prioridade: media
                  status: aberto
        """
    global chamados
    return chamados, 200

@app.get("/chamados/<int:chamado_id>")
def read_chamado_by_id(chamado_id):
    """Obter Chamado pelo ID
        Essa rota lista os chamados na API com o ID especificado.
        ---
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
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return {
        "message": "Chamado não encontrado"
    }, 404

@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    """Atualizar Chamado pelo ID
    Essa rota atualiza o chamado com o ID especificado.
    ---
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
              example: media
            status:
              type: string
              example: em andamento
    responses:
      200:
        description: Chamado atualizado
      404:
        description: Chamado não encontrado
    """
    # 1 - Localizar o chamado que o usuário deseja atualizar
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            # 2 - Obter os dados do cliente
            dados = request.get_json()

            # 3 - Atualizar as informações
            dados["id"] = chamado_id
            chamados[indice] = dados

            # 4 - Retornar o resultado para o cliente
            return {
                "message": "Chamado atualizado",
                "chamado": dados
            }, 200
    return {"message": "Chamado não encontrado"}, 404

@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    """Deletar Chamado pelo ID
    Essa rota remove o chamado com o ID especificado.
    ---
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: ID do chamado
    responses:
      200:
        description: Chamado deletado
      404:
        description: Chamado não encontrado
    """
    # 1 - Localizar o chamado que o usuário deseja deletar
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            # 2 - Deletar o chamado da lista
            chamados.pop(indice)

            # 3 - Retornar o resultado para o cliente
            return {
                "message": "Chamado deletado"
            }, 200
    return {"message": "Chamado não encontrado"}, 404
