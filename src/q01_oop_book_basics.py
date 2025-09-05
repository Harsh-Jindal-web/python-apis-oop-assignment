class Book:
    """Basic Book with title, author, and price."""
    def __init__(self, title: str, author: str, price: float) -> None:
        self.title = str(title)
        self.author = str(author)
        self.price = float(price)

    def get_details(self) -> str:
        return f"Title: {self.title}, Author: {self.author}, Price: {self.price:.2f}"


if __name__ == "__main__":
    books = [
        Book("Clean Code", "Robert C. Martin", 499.0),
        Book("Fluent Python", "Luciano Ramalho", 899.5),
        Book("The Pragmatic Programmer", "Andrew Hunt", 650.0),
    ]
    for b in books:
        print(b.get_details())
