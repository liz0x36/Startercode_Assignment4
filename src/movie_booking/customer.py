"""Customer domain model."""


class Customer:
    """Represents a customer with a name and age."""

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def __repr__(self) -> str:
        return f"Customer(name={self.name!r}, age={self.age})"
