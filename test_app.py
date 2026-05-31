import pytest
import requests

BASE_URL = "http://localhost:5000"

def test_home_endpoint():
    response = requests.get(BASE_URL)
    assert response.status_code == 200

def test_home_json():
    response = requests.get(BASE_URL)
    data = response.json()
    assert "message" in data
    assert data["message"] == "Hello, DevOps!"