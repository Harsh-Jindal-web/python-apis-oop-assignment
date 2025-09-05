class Book:
    """Book with discount encapsulation via getter/setter."""
    def __init__(self, title: str, author: str, price: float, discount: float = 0.1) -> None:
        self.title = str(title)
        self.author = str(author)
        self.price = float(price)
        self._discount = 0.0  # default then set via setter for validation
        self.set_discount(discount)

    def get_discount(self) -> float:
        return self._discount

    def set_discount(self, value: float) -> None:
        try:
            value = float(value)
        except (TypeError, ValueError):
            raise ValueError("Discount must be a number between 0.0 and 0.9")
        if not (0.0 <= value <= 0.9):
            raise ValueError("Discount must be between 0.0 and 0.9 (inclusive)")
        self._discount = value

    def get_price_after_discount(self) -> float:
        return self.price * (1.0 - self._discount)

    def get_details(self) -> str:
        return f"Title: {self.title}, Author: {self.author}, Price: {self.price:.2f}"


if __name__ == "__main__":
    b = Book("Clean Code", "Robert C. Martin", 500.0)
    print(b.get_details())
    print("Default discount:", b.get_discount())
    b.set_discount(0.25)
    print("Updated discount:", b.get_discount())
    print("Price after discount:", f"{b.get_price_after_discount():.2f}")
