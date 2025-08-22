# app/main.py

from flask import Flask, jsonify, request
from pydantic import ValidationError

# Importa nosso novo modelo
from models.user import User


app = Flask(__name__)

# --- Nosso "banco de dados" em memória agora usará objetos User ---
# Pydantic garante que esses dados já nascem válidos
users_db = {
    1: User(id=1, name="Alice", email="alice@example.com"),
    2: User(id=2, name="Bob", email="bob@example.com"),
}

@app.route('/', methods=['GET'])
def hello_world():
    return 'Hello, World!'

# --- Endpoint 1: Refatorado para usar o modelo Pydantic ---
@app.route('/api/users', methods=['GET'])
def get_all_users():
    """
    Este endpoint retorna uma lista de todos os usuários cadastrados.
    """
    # 1. Pega todos os valores do nosso dicionário de banco de dados.
    #    Isso nos dá uma lista de objetos User do Pydantic.
    all_users_objects = list(users_db.values())
    
    # 2. Converte cada objeto User do Pydantic em um dicionário.
    #    Usamos uma list comprehension para fazer isso de forma concisa.
    users_as_dicts = [user.model_dump() for user in all_users_objects]
    
    # 3. Retorna a lista de dicionários como uma resposta JSON.
    return jsonify(users_as_dicts), 200

# --- Endpoint 1: Refatorado para usar o modelo Pydantic ---
@app.route('/api/user/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """
    Este endpoint retorna um usuário com base no ID.
    """
    user = users_db.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
        
    # Usamos .model_dump() para converter o objeto Pydantic em um dicionário
    # que pode ser serializado para JSON.
    return jsonify(user.model_dump()), 200

# --- Endpoint NOVO: Demonstra a validação na criação de um usuário ---
@app.route('/api/users', methods=['POST'])
def create_user():
    """
    Cria um novo usuário a partir de um corpo JSON.
    A validação é feita automaticamente pelo Pydantic.
    """
    try:
        user_data = request.get_json()
        new_user = User(**user_data)
        users_db[new_user.id] = new_user
        return jsonify(new_user.model_dump()), 201
        
    except ValidationError as e:
        return jsonify({"error": "Invalid input", "details": e.errors()}), 400
    except Exception:
        return jsonify({"error": "Invalid JSON format"}), 400
    
# O endpoint com erro proposital continua o mesmo...
@app.route('/api/process', methods=['POST'])
def process_data():

    """
    No terminal:
    # -X POST especifica o método
    # -H define o tipo de conteúdo como JSON
    # -d envia os dados no corpo da requisição
    curl -X POST http://127.0.0.1:5000/api/process \
    -H "Content-Type: application/json" \
    -d '{"value": 10}'

    Este endpoint deveria processar um 'value' e retornar seu dobro.
    !! BUG INTENCIONAL !!: Ele não trata o caso em que 'value' não é um número,
    causando um erro interno no servidor (500 Internal Server Error).
    """
    payload = {"value": "10a"}

    try:
        result = int(payload.get("value")) * 2
        return jsonify({"processed_result": result}), 200
    except (TypeError, ValueError):
        return jsonify({"error": "Internal Server Error: Failed to process value"}), 500


if __name__ == '__main__':
    app.run(debug=True)