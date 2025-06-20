# cafeteria.py
from flask import Flask, request, jsonify
from ddtrace import patch_all
from werkzeug.exceptions import BadRequest, NotFound
import random

patch_all()

app = Flask(__name__)

pedidos = {}
cafes_disponiveis = ["expresso", "latte", "capuccino"]

@app.route("/")
def inicio():
    return "☕ Bem-vindo à Cafeteria Digital!"

@app.route("/pedido", methods=["POST"])
def fazer_pedido():
    dados = request.json
    nome = dados.get("nome")
    cafe = dados.get("cafe")

    if cafe not in cafes_disponiveis:
        raise BadRequest(f"Café '{cafe}' não disponível.")

    pedido_id = str(random.randint(1000, 9999))
    pedidos[pedido_id] = {"nome": nome, "cafe": cafe, "status": "em preparo"}

    return jsonify({"mensagem": "Pedido realizado com sucesso!", "pedido_id": pedido_id})

@app.route("/status/<pedido_id>")
def status_pedido(pedido_id):
    pedido = pedidos.get(pedido_id)
    if not pedido:
        raise NotFound("Pedido não encontrado.")

    return jsonify(pedido)

@app.errorhandler(BadRequest)
def handle_bad_request(e):
    return jsonify({"erro": str(e)}), 400

@app.errorhandler(NotFound)
def handle_not_found(e):
    return jsonify({"erro": str(e)}), 404

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5050)
