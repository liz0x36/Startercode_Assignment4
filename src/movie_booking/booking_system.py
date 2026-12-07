"""Core booking business logic for the Movie Ticket Booking System."""

from movie_booking.customer import Customer
from movie_booking.movie import Movie


class BookingSystem:
    """Enforces business rules and processes movie ticket bookings."""

    MIN_AGE = 13

    def book_ticket(self, customer: Customer, movie: Movie, tickets: int) -> dict:
        """Attempt to book tickets for a customer and movie.

        Business Rules:
            1. Customers must be at least 13 years old to book tickets.
            2. Ticket quantity must be greater than zero.
            3. Customers cannot book more tickets than available seats.
            4. Successful bookings reduce the available seat count.
            5. Sold-out movies cannot accept additional bookings.
        """
        if customer.age < self.MIN_AGE:
            return {
                "success": False,
                "message": "Customer does not meet age requirement",
            }
        if tickets <= 0:
            return {
                "success": False,
                "message": "Invalid ticket quantity",
            }
        if movie.available_seats == 0:
            return {
                "success": False,
                "message": "Movie sold out",
            }
        if movie.available_seats < tickets:
            return {
                "success": False,
                "message": "Not enough seats available",
            }
        movie.available_seats -= tickets
        return {
            "success": True,
            "message": "Booking successful",
            "tickets": tickets,
        }
