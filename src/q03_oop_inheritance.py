class Book:
    def __init__(self, title: str, author: str, price: float, discount: float = 0.1) -> None:
        self.title = str(title)
        self.author = str(author)
        self.price = float(price)
        self._discount = float(discount)

    def get_price_after_discount(self) -> float:
        return self.price * (1.0 - self._discount)

    def get_details(self) -> str:
        return f"Title: {self.title}, Author: {self.author}, Price: {self.price:.2f}"


class EBook(Book):
    def __init__(self, title: str, author: str, price: float, file_size: float, discount: float = 0.1) -> None:
        super().__init__(title, author, price, discount)
        self.file_size = float(file_size)

    def get_details(self) -> str:
        base = super().get_details()
        return f"{base}, File Size: {self.file_size:.1f}MB"


if __name__ == "__main__":
    eb = EBook("Automate the Boring Stuff", "Al Sweigart", 299.0, file_size=2.5, discount=0.2)
    print(eb.get_details())
    print("Discounted price:", f"{eb.get_price_after_discount():.2f}")
