# Python APIs + OOP Assignment

## Setup
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run each script
```bash
python src/q01_oop_book_basics.py
python src/q02_oop_encapsulation.py
python src/q03_oop_inheritance.py
python src/q04_oop_polymorphism.py
python src/q05_oop_all_in_one.py
python src/q06_requests_get.py
python src/q07_requests_get_params.py
python src/q08_requests_post.py
python src/q09_requests_put_delete.py
python src/q10_http_status_classifier.py
python src/q11_fetch_with_status_handling.py
python src/q12_cli_http_client.py GET https://jsonplaceholder.typicode.com/posts/1
```

## Notes
- Uses Python 3.10+ and only stdlib + `requests`.
- Network calls use https://jsonplaceholder.typicode.com (a free fake API).
- `tests/smoke_tests.py` runs each file; it will make real HTTP calls.
