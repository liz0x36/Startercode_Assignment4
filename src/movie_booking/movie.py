"""Movie domain model."""


class Movie:
    """Represents a movie screening with a title and available seat count."""

    def __init__(self, title: str, seats: int):
        self.title = title
        self.available_seats = seats

    def __repr__(self) -> str:
        return f"Movie(title={self.title!r}, available_seats={self.available_seats})"
