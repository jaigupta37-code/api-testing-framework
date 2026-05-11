import requests
from utils.logger import logger

BASE_URL = "https://jsonplaceholder.typicode.com"


def get_request(endpoint):

    logger.info(f"Sending GET request to {endpoint}")

    response = requests.get(f"{BASE_URL}{endpoint}")

    logger.info(f"Response Status Code: {response.status_code}")

    return response


def post_request(endpoint, payload):

    logger.info(f"Sending POST request to {endpoint}")

    response = requests.post(
        f"{BASE_URL}{endpoint}",
        json=payload
    )

    logger.info(f"Response Status Code: {response.status_code}")

    return response


def put_request(endpoint, payload):

    logger.info(f"Sending PUT request to {endpoint}")

    response = requests.put(
        f"{BASE_URL}{endpoint}",
        json=payload
    )

    logger.info(f"Response Status Code: {response.status_code}")

    return response


def delete_request(endpoint):

    logger.info(f"Sending DELETE request to {endpoint}")

    response = requests.delete(f"{BASE_URL}{endpoint}")

    logger.info(f"Response Status Code: {response.status_code}")

    return response