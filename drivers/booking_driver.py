"""Application Driver Layer for the Movie Ticket Booking System.

Separates high-level acceptance test business intent (Given/When/Then) from
internal implementation details (Movie, Customer, BookingSystem classes and
raw result dictionaries). If the underlying domain API or data representation
changes, only this driver needs to be updated — acceptance test scenarios
remain completely decoupled and unaffected.
"""

from typing import Optional

from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


class BookingDriver:
    """High-level application driver encapsulating booking operations and queries."""

    def __init__(self) -> None:
        self._system: BookingSystem = BookingSystem()
        self._movie: Optional[Movie] = None
        self._customer: Optional[Customer] = None
        self._last_result: Optional[dict] = None

    def reset(self) -> None:
        """Reset driver state between independent scenarios."""
        self._system = BookingSystem()
        self._movie = None
        self._customer = None
        self._last_result = None

    # --- Setup (Given) operations ---

    def create_movie(self, title: str, seats: int) -> None:
        """Register a movie screening with the specified number of available seats."""
        self._movie = Movie(title, seats)

    def create_customer(self, name: str, age: int) -> None:
        """Register a customer with the given name and age."""
        self._customer = Customer(name, age)

    # --- Action (When) operations ---

    def book_tickets(self, count: int) -> dict:
        """Execute a ticket booking attempt for the active customer and movie."""
        if self._movie is None:
            raise RuntimeError("A movie must be created before booking tickets.")
        if self._customer is None:
            raise RuntimeError("A customer must be created before booking tickets.")

        self._last_result = self._system.book_ticket(
            self._customer, self._movie, count
        )
        return self._last_result

    # --- Verification (Then) queries ---

    def is_booking_successful(self) -> bool:
        """Return True if the most recent booking attempt succeeded."""
        if self._last_result is None:
            raise RuntimeError("No booking attempt has been executed yet.")
        return bool(self._last_result.get("success", False))

    def is_booking_rejected(self) -> bool:
        """Return True if the most recent booking attempt was rejected."""
        return not self.is_booking_successful()

    def get_booking_message(self) -> str:
        """Return the human-readable status or rejection reason from the last booking."""
        if self._last_result is None:
            raise RuntimeError("No booking attempt has been executed yet.")
        return str(self._last_result.get("message", ""))

    def get_booked_ticket_count(self) -> int:
        """Return the number of tickets confirmed in the last successful booking."""
        if self._last_result is None:
            raise RuntimeError("No booking attempt has been executed yet.")
        return int(self._last_result.get("tickets", 0))

    def get_remaining_seats(self) -> int:
        """Return the current number of available seats for the active movie."""
        if self._movie is None:
            raise RuntimeError("No movie has been created yet.")
        return self._movie.available_seats

    def is_movie_sold_out(self) -> bool:
        """Return True if the active movie has zero seats remaining."""
        return self.get_remaining_seats() == 0
