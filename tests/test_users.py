from utils.api_helper import (
    get_request,
    post_request,
    put_request,
    delete_request
)


def test_get_users():

    response = get_request("/users")

    data = response.json()

    assert response.status_code == 200
    assert len(data) > 0


def test_create_user():

    payload = {
        "name": "Jai",
        "job": "QA Engineer"
    }

    response = post_request("/users", payload)

    data = response.json()

    assert response.status_code == 201
    assert data["name"] == "Jai"


def test_update_user():

    payload = {
        "name": "Jai Gupta",
        "job": "Senior QA Engineer"
    }

    response = put_request("/users/1", payload)

    data = response.json()

    assert response.status_code == 200
    assert data["job"] == "Senior QA Engineer"


def test_delete_user():

    response = delete_request("/users/1")

    assert response.status_code == 200