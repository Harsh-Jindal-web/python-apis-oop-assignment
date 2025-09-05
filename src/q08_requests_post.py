import requests
import json


def main():
    url = "https://jsonplaceholder.typicode.com/posts"
    payload = {
        "title": "OOPs Assignment",
        "body": "Learning Python requests",
        "userId": 101,
    }
    resp = requests.post(url, json=payload, timeout=10)
    print("Status code:", resp.status_code)
    try:
        print("Response JSON:")
        print(json.dumps(resp.json(), indent=2))
    except ValueError:
        print("No JSON response body.")


if __name__ == "__main__":
    main()
