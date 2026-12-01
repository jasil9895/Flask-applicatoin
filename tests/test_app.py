"""Unit tests for the Flask application."""

from __future__ import annotations

import pytest

from app import create_app


@pytest.fixture()
def client():
    """Provide a Flask test client configured for testing."""
    app = create_app({"TESTING": True})
    with app.test_client() as test_client:
        yield test_client


def test_index_returns_html(client) -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert b"Flask Application Ready" in response.data


def test_health_returns_ok(client) -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_api_hello_default_and_custom(client) -> None:
    default_resp = client.get("/api/hello")
    assert default_resp.status_code == 200
    assert default_resp.get_json() == {"message": "Hello, World!"}

    custom_resp = client.get("/api/hello?name=Alice")
    assert custom_resp.status_code == 200
    assert custom_resp.get_json() == {"message": "Hello, Alice!"}

    blank_resp = client.get("/api/hello?name=   ")
    assert blank_resp.status_code == 200
    assert blank_resp.get_json() == {"message": "Hello, World!"}
