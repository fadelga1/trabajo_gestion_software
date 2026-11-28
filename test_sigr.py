
import pytest
from app import app, db

@pytest.fixture
def cliente():
    app.config.update(
        TESTING=True,
        SQLALCHEMY_DATABASE_URI="sqlite://"
    )

    with app.app_context():
        db.create_all()
        yield app.test_client()
        db.session.remove()
        db.drop_all()

def test_pagina_login(cliente):
    respuesta = cliente.get('/login')
    assert respuesta.status_code == 200

def test_login_incorrecto(cliente):
    respuesta = cliente.post('/login', data={
        'email': 'usuario@prueba.com',
        'password': 'incorrecta'
    })
    assert respuesta.status_code == 200
    assert b'Credenciales inv' in respuesta.data

def test_api_sin_autenticacion(cliente):
    respuesta = cliente.get('/api/pedidos/seguimiento')
    assert respuesta.status_code == 302
