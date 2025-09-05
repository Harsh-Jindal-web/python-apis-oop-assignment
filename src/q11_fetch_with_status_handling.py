import requests


def fetch_data(url: str) -> None:
    try:
        resp = requests.get(url, timeout=10)
        code = resp.status_code
        if code == 200:
            print("Success")
        elif 400 <= code <= 499:
            print("Client Error")
        elif 500 <= code <= 599:
            print("Server Error")
        else:
            print(f"Unexpected status code: {code}")
    except requests.exceptions.Timeout:
        print("Request timed out")
    except requests.exceptions.ConnectionError:
        print("Connection error")
    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")


if __name__ == "__main__":
    print("---- Valid URL (200) ----")
    fetch_data("https://jsonplaceholder.typicode.com/posts/1")
    print("---- Not found (404) ----")
    fetch_data("https://jsonplaceholder.typicode.com/invalid")
    print("---- Bad host (exception) ----")
    fetch_data("http://does-not-exist.example")
