from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)
ARQUIVO_JSON = 'agendamentos.json'

git init
if not os.path.exists(ARQUIVO_JSON):
    with open(ARQUIVO_JSON, 'w') as f:
        json.dump([], f)

def ler_dados():
    with open(ARQUIVO_JSON, 'r') as f:
        return json.load(f)

def salvar_dados(dados):
    with open(ARQUIVO_JSON, 'w') as f:
        json.dump(dados, f, indent=4)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/agendar', methods=['POST'])
def agendar():
    dados = ler_dados()
    novo_agendamento = request.json
    novo_agendamento['id'] = len(dados) + 1
    dados.append(novo_agendamento)
    salvar_dados(dados)
    return jsonify({"message": "Sucesso!"})

@app.route('/consultar/<cpf>', methods=['GET'])
def consultar(cpf):
    dados = ler_dados()
    resultados = [a for a in dados if a['cpf'] == cpf]
    return jsonify(resultados)

@app.route('/cancelar/<int:id>', methods=['DELETE'])
def cancelar(id):
    dados = ler_dados()
    dados = [a for a in dados if a['id'] != id]
    salvar_dados(dados)
    return jsonify({"message": "Cancelado!"})

if __name__ == '__main__':
    app.run(debug=True)