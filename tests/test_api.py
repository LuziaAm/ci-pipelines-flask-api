# tests/test_api.py

import pytest
from app.main import app # Importa a nossa aplicação Flask

@pytest.fixture
def client():
    """Cria um cliente de teste para a nossa aplicação."""
    with app.test_client() as client:
        yield client

# --- Testes para o Endpoint 1 (/api/user/<user_id>) ---

def test_get_user_success(client):
    """
    Cenário de Teste: Sucesso (Happy Path)
    Verifica se a API retorna os dados corretos de um usuário existente e o status 200.
    """
    response = client.get('/api/user/1')
    assert response.status_code == 200
    assert response.json == {"name": "Alice", "email": "alice@example.com"}

def test_get_user_not_found(client):
    """
    Cenário de Teste: Falha Esperada
    Verifica se a API retorna um erro 404 quando o usuário não existe.
    """
    response = client.get('/api/user/99')
    assert response.status_code == 404
    assert response.json == {"error": "User not found"}


# --- Testes para o Endpoint Corrigido (/api/process) ---

def test_process_data_success(client):
    """
    Cenário de Teste: Sucesso (Happy Path)
    Verifica se a API processa um valor numérico válido corretamente.
    """
    response = client.post('/api/process', json={"value": 25})
    assert response.status_code == 200
    assert response.json == {"processed_result": 50}

def test_process_data_invalid_value(client):
    """
    Cenário de Teste: Falha (Valor Inválido)
    Verifica se a API retorna 400 quando o valor não é um número.
    """ 
    response = client.post('/api/process', json={"value": "abc"})
    assert response.status_code == 400
    assert "error" in response.json
    assert "cannot be converted to an integer" in response.json["error"]

def test_process_data_missing_key(client):
    """
    Cenário de Teste: Falha (Chave Faltando)
    Verifica se a API retorna 400 quando a chave 'value' não está no payload.
    """
    response = client.post('/api/process', json={"data": 10}) # Payload sem a chave 'value'
    assert response.status_code == 400
    assert "error" in response.json
    assert "Missing 'value' key" in response.json["error"]

def test_process_data_no_json(client):
    """
    Cenário de Teste: Falha (Sem JSON)
    Verifica se a API retorna 400 quando nenhum JSON é enviado.
    """
    # Enviando a requisição sem o header 'Content-Type: application/json' e sem corpo
    response = client.post('/api/process')
    assert response.status_code == 400
    assert "error" in response.json
    assert "Invalid JSON format" in response.json["error"]