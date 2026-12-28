
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_post_returns_200():
    response = requests.get(f"{BASE_URL}/posts/1")
    assert response.status_code == 200


def test_get_post_has_title():
    response = requests.get(f"{BASE_URL}/posts/1")
    assert "title" in response.json()


def test_get_post_has_correct_userid():
    response = requests.get(f"{BASE_URL}/posts/1")
    assert response.json()["userId"] == 1


def test_get_missing_post_returns_404():
    response = requests.get(f"{BASE_URL}/posts/9999")
    assert response.status_code == 404
