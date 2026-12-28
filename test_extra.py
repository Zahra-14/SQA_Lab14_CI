
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_extra_get_post():
    response = requests.get(f"{BASE_URL}/posts/1")

    assert response.status_code == 200


def test_extra_create_post():
    data = {
        "title": "SQA Lab 14",
        "body": "Testing GitHub Actions",
        "userId": 1
    }

    response = requests.post(
        f"{BASE_URL}/posts",
        json=data
    )

    assert response.status_code == 201
