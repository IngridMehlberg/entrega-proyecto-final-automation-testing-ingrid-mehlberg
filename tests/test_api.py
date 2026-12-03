
# ============================================================
# IMPORTACIONES
# ============================================================

import pytest
import requests

from utils.logger import logger


# ============================================================
# CONFIGURACIÓN
# ============================================================

BASE_URL = "https://jsonplaceholder.typicode.com/posts"


# ============================================================
# TEST 1: OBTENER LISTADO DE POSTS (GET)
# ============================================================

@pytest.mark.api
def test_api_get_posts():
    """Valida obtención del listado de posts (GET)."""

    logger.info("Enviando petición GET a %s", BASE_URL)

    response = requests.get(BASE_URL, timeout=10)

    logger.info(
        "Respuesta GET recibida con status code: %d",
        response.status_code
    )

    assert response.status_code == 200

    datos = response.json()

    assert isinstance(datos, list)
    assert len(datos) > 0

    # Tomamos el primer elemento con [0] para revisar sus campos
    primer_post = datos[0]

    assert "id" in primer_post
    assert "title" in primer_post
    assert "body" in primer_post
    assert "userId" in primer_post


# ============================================================
# TEST 2: CREAR UN NUEVO POST (POST)
# ============================================================

@pytest.mark.api
def test_api_create_post():
    """Valida creación de un nuevo post (POST)."""

    payload = {
        "title": "Prueba de Automatización",
        "body": "Contenido generado para el proyecto final de QA",
        "userId": 1
    }

    headers = {
        "Content-type": "application/json; charset=UTF-8"
    }

    logger.info(
        "Enviando petición POST a %s con payload: %s",
        BASE_URL,
        payload
    )

    response = requests.post(
        BASE_URL,
        json=payload,
        headers=headers,
        timeout=10
    )

    logger.info(
        "Respuesta POST recibida con status code: %d",
        response.status_code
    )

    assert response.status_code == 201

    datos = response.json()

    assert datos["title"] == payload["title"]
    assert datos["body"] == payload["body"]
    assert datos["userId"] == payload["userId"]
    assert "id" in datos


# ============================================================
# TEST 3: ELIMINAR UN POST (DELETE)
# ============================================================

@pytest.mark.api
def test_api_delete_post():
    """Valida eliminación de un post existente (DELETE)."""

    url_item = f"{BASE_URL}/1"

    logger.info("Enviando petición DELETE a %s", url_item)

    response = requests.delete(url_item, timeout=10)

    logger.info(
        "Respuesta DELETE recibida con status code: %d",
        response.status_code
    )

    assert response.status_code == 200