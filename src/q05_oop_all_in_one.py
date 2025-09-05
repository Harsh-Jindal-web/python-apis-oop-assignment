from typing import Iterable, Iterator, List, Optional


class Price:
    """Represents a money value with a currency (default INR)."""
    def __init__(self, value: float, currency: str = "INR") -> None:
        try:
            value = float(value)
        except (TypeError, ValueError):
            raise ValueError("Price value must be numeric")
        if value < 0:
            raise ValueError("Price value cannot be negative")
        if not isinstance(currency, str) or not currency:
            raise ValueError("Currency must be a non-empty string")
        self.value = round(value, 2)
        self.currency = currency.upper()

    def __repr__(self) -> str:
        return f"Price(value={self.value:.2f}, currency='{self.currency}')"

    def __str__(self) -> str:
        return f"{self.currency} {self.value:.2f}"


class Book:
    def __init__(self, title: str, author: str, price: Price) -> None:
        if not isinstance(price, Price):
            raise TypeError("price must be a Price instance")
        self.title = str(title)
        self.author = str(author)
        self.price = price

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Book):
            return NotImplemented
        # Compare title + author (case-insensitive, trimmed)
        return (self.title.strip().lower(), self.author.strip().lower()) == (
            other.title.strip().lower(),
            other.author.strip().lower(),
        )

    def __str__(self) -> str:
        return f"'{self.title}' by {self.author} — {self.price}"

    @classmethod
    def from_dict(cls, d: dict) -> "Book":
        """Create Book from dict:
        {
            "title": "...",
            "author": "...",
            "price": {"value": 499, "currency": "INR"}  # currency optional
        }
        """
        title = d.get("title")
        author = d.get("author")
        price_info = d.get("price", {})
        if title is None or author is None:
            raise ValueError("title and author are required")
        value = price_info.get("value")
        currency = price_info.get("currency", "INR")
        return cls(title=title, author=author, price=Price(value, currency))


class Inventory:
    """A simple in-memory collection of books."""
    def __init__(self) -> None:
        self._books: List[Book] = []

    def add_book(self, book: Book) -> None:
        if not isinstance(book, Book):
            raise TypeError("Only Book instances can be added")
        self._books.append(book)

    def remove_book(self, title: str, author: str) -> bool:
        key = (title.strip().lower(), author.strip().lower())
        for i, b in enumerate(self._books):
            if (b.title.strip().lower(), b.author.strip().lower()) == key:
                del self._books[i]
                return True
        return False

    def find_by_author(self, author: str) -> List[Book]:
        key = author.strip().lower()
        return [b for b in self._books if b.author.strip().lower() == key]

    def __len__(self) -> int:
        return len(self._books)

    def __iter__(self) -> Iterator[Book]:
        return iter(self._books)


if __name__ == "__main__":
    # Demo
    data = [
        {"title": "Clean Architecture", "author": "Robert C. Martin", "price": {"value": 699, "currency": "INR"}},
        {"title": "Python Tricks", "author": "Dan Bader", "price": {"value": 399}},
        {"title": "Effective Python", "author": "Brett Slatkin", "price": {"value": 549, "currency": "INR"}},
    ]
    inv = Inventory()
    books = [Book.from_dict(d) for d in data]
    for b in books:
        inv.add_book(b)

    print("All books:")
    for b in inv:
        print(" -", b)

    removed = inv.remove_book("Python Tricks", "Dan Bader")
    print("Removed 'Python Tricks':", removed)
    print("Inventory size after removal:", len(inv))

    print("Books by Brett Slatkin:")
    for b in inv.find_by_author("Brett Slatkin"):
        print(" -", b)
