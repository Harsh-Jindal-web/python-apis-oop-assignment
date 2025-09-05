import requests
import json


def do_put():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    payload = {
        "id": 1,
        "title": "Updated Title",
        "body": "Updated content",
        "userId": 1,
    }
    resp = requests.put(url, json=payload, timeout=10)
    try:
        print("PUT response JSON:")
        print(json.dumps(resp.json(), indent=2))
    except ValueError:
        print("PUT response had no JSON.")
    return resp.status_code


def do_delete():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    resp = requests.delete(url, timeout=10)
    return resp.status_code


if __name__ == "__main__":
    print("PUT status:", do_put())
    print("DELETE status:", do_delete())
