import sys
import json
import requests


def main(argv):
    if not argv or len(argv) < 2:
        print("No args supplied — running default GET example...\n")
        argv = ["GET", "https://jsonplaceholder.typicode.com/posts/1"]


    method = argv[0].upper()
    url = argv[1]
    body = None

    allowed = {"GET", "POST", "PUT", "DELETE"}
    if method not in allowed:
        print(f"Invalid method '{method}'. Allowed: {', '.join(sorted(allowed))}")
        sys.exit(2)

    if method in {"POST", "PUT"}:
        if len(argv) < 3:
            print(f"{method} requires a JSON body as the third argument")
            sys.exit(3)
        raw = argv[2]
        try:
            body = json.loads(raw)
        except json.JSONDecodeError as e:
            print(f"Invalid JSON body: {e}")
            sys.exit(4)

    try:
        resp = requests.request(method, url, json=body, timeout=15)
        print("Status:", resp.status_code)
        # Try JSON first; fallback to text
        try:
            data = resp.json()
            print(json.dumps(data, indent=2))
        except ValueError:
            print(resp.text)
    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")
        sys.exit(5)


if __name__ == "__main__":
    main(sys.argv[1:])
