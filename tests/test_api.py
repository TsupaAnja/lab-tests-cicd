import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_users():
    response = requests.get(f"{BASE_URL}/users")
    assert response.status_code == 200
    users = response.json()
    assert len(users) == 10
    assert users[0]["name"] == "Leanne Graham"

def test_create_user():
    payload = {
        "name": "Елена Сидорова",
        "email": "elena@testengineer.ru"
    }
    response = requests.post(f"{BASE_URL}/users", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Елена Сидорова"