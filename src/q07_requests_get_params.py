import requests
import json


def main():
    url = "https://jsonplaceholder.typicode.com/comments"
    params = {"postId": 1}
    resp = requests.get(url, params=params, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    print("Count:", len(data))
    print("First 2 items:")
    print(json.dumps(data[:2], indent=2))


if __name__ == "__main__":
    main()
