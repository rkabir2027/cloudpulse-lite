
import pytest

from app.app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_home_page(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"CloudPulse Lite" in response.data


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "healthy"}


def test_application_info(client):
    response = client.get("/api/info")
    data = response.get_json()

    assert response.status_code == 200
    assert data["application"] == "CloudPulse Lite"
    assert "version" in data
    assert "environment" in data
    assert data["hostname"]


def test_invalid_endpoint(client):
    response = client.get("/invalid")

    assert response.status_code == 404
