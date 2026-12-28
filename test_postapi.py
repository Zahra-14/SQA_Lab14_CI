
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_create_post_returns_201():
    data = {
        "title": "SQA Lab 13",
        "body": "Testing API with pytest",
        "userId": 1
    }

    response = requests.post(
        f"{BASE_URL}/posts",
        json=data
    )

    assert response.status_code == 201


def test_create_post_has_title():
    data = {
        "title": "My Test Post",
        "body": "Testing post title",
        "userId": 1
    }

    response = requests.post(
        f"{BASE_URL}/posts",
        json=data
    )

    assert response.json()["title"] == "My Test Post"


def test_update_post_returns_200():
    data = {
        "title": "Updated SQA Post"
    }

    response = requests.put(
        f"{BASE_URL}/posts/1",
        json=data
    )

    assert response.status_code == 200
