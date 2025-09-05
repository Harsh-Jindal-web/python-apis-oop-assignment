class Book:
    def __init__(self, title: str, author: str, price: float) -> None:
        self.title = title
        self.author = author
        self.price = float(price)

    def get_details(self) -> str:
        return f"Title: {self.title}, Author: {self.author}, Price: {self.price:.2f}"


class EBook(Book):
    def __init__(self, title: str, author: str, price: float, file_size: float) -> None:
        super().__init__(title, author, price)
        self.file_size = float(file_size)

    def get_details(self) -> str:
        return f"{super().get_details()}, File Size: {self.file_size:.1f}MB"


def print_details(obj):
    # Duck typing: if it quacks (has get_details), we call it.
    if hasattr(obj, "get_details") and callable(getattr(obj, "get_details")):
        print(obj.get_details())
    else:
        print(str(obj))


if __name__ == "__main__":
    items = [
        Book("Refactoring", "Martin Fowler", 799.0),
        EBook("Effective Python", "Brett Slatkin", 499.0, 1.8),
        Book("Design Patterns", "GoF", 699.0),
        EBook("Serious Python", "Julien Danjou", 399.0, 2.2),
    ]
    for it in items:
        print_details(it)
