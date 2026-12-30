from http import HTTPStatus

# from fastapi.testclient import TestClient

# from fast_zero.app import app

# client is now a pytest fixture on conftest.py, repassed to functions


def test_root_deve_retornar_ok_e_ola_mundo(client):
    # client = TestClient(app)  # Arrange (Organizar) - ambiente/contexto

    response = client.get('/')  # Act (Agir) - declarar a rota alvo do teste
    # ou SUT (Sistema Sob Teste, pt-br) e a ação/método

    assert response.status_code == HTTPStatus.OK  # Assert (Afirmar) -
    # verificação booeleana (afirmar que a resposta do teste é a resposta
    # esperada, ou não: True ou False)
    assert response.json() == {'message': 'Olá Mundo!'}  # Assert (Afirmar) -
    # verificação booeleana (afirmar que a resposta do teste é a resposta
    # esperado, ou não: True ou False)


def test_url_ola_mundo_retorna_html(client):
    # client = TestClient(app)  # Arrange

    response = client.get('/ola-mundo-html')  # Act
    # print(response)

    assert response.status_code == HTTPStatus.OK  # Assert

    assert '<h1>Olá mundo!</h1>' in response.text  # Assert


def test_create_user(client):
    # client = TestClient(app)  # Arrange

    response = client.post(
            '/users/',
            json={
                    'username': 'alice',
                    'email': 'alice@example.com',
                    'password': 'secret',
                },
            )  # Act
    print(response)

    assert response.status_code == HTTPStatus.CREATED  # Assert

    assert response.json() == {
                 'username': 'alice',
                 'email': 'alice@example.com',
                 'id': 1,
            }  # Assert - verify if response dict is the dict expected


def test_read_users(client):
    response = client.get('/users/')

    print(response)

    assert response.status_code == HTTPStatus.OK

    assert response.json() == {
            'users': [
                {
                    'username': 'alice',
                    'email': 'alice@example.com',
                    'id': 1,
                }
            ]
    }   # Assert - verify if response dict is the dict expected
