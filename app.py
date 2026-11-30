from flask import Flask, request

app = Flask(__name__)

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
    """ ROTA INICIAL DA APLICAÇÃO """
    return {
        "mensagem": "API de chamados em funcionamento"
    }

@app.post("/chamados")
def create_chamado():
    """ ROTA PARA CRIAR UM NOVO CHAMADO """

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
def get_chamados():
    """ ROTA PARA OBTER A LISTA DE CHAMADOS """
    global chamados
    return chamados, 200

@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    """ ROTA PARA OBTER UM CHAMADO ESPECÍFICO PELO ID """
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return {
        "mensagem": "Chamado não encontrado"
    }, 404