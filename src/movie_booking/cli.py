"""Command-line interface for demonstrating the Movie Ticket Booking System."""

import argparse
import sys

from movie_booking import BookingSystem, Customer, Movie, __version__


def run_demo() -> int:
    """Execute a built-in demonstration covering key booking business rules."""
    system = BookingSystem()
    movie = Movie("The Batman", 20)

    print(f"Movie Ticket Booking System v{__version__}")
    print("=" * 52)
    print(f"Movie: {movie.title} | Initial Available Seats: {movie.available_seats}\n")

    scenarios = [
        (Customer("Alice", 25), 2, "Valid adult booking"),
        (Customer("Tim", 10), 1, "Underage customer (< 13)"),
        (Customer("Bob", 30), 0, "Invalid ticket quantity (0)"),
        (Customer("Carol", 22), 25, "Exceeds available seats"),
    ]

    for customer, qty, label in scenarios:
        result = system.book_ticket(customer, movie, qty)
        status = "SUCCESS" if result["success"] else "REJECTED"
        print(
            f"[{status}] {label}: {customer.name} (age {customer.age}) "
            f"requested {qty} ticket(s) -> {result['message']} "
            f"| Remaining seats: {movie.available_seats}"
        )

    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="movie-booking",
        description="Movie Ticket Booking System CLI",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"movie-booking-system {__version__}",
    )
    parser.add_argument("--movie", help="Movie title (runs single booking when provided)")
    parser.add_argument("--seats", type=int, default=20, help="Initial available seats (default: 20)")
    parser.add_argument("--customer", default="Guest", help="Customer name (default: Guest)")
    parser.add_argument("--age", type=int, default=25, help="Customer age (default: 25)")
    parser.add_argument("--tickets", type=int, default=2, help="Number of tickets to book (default: 2)")
    return parser


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.movie:
        return run_demo()

    system = BookingSystem()
    movie = Movie(args.movie, args.seats)
    customer = Customer(args.customer, args.age)
    result = system.book_ticket(customer, movie, args.tickets)

    status = "SUCCESS" if result["success"] else "REJECTED"
    print(f"Movie Ticket Booking System v{__version__}")
    print(f"Movie: {movie.title} (initial seats: {args.seats})")
    print(f"Customer: {customer.name} (age: {customer.age})")
    print(f"Requested Tickets: {args.tickets}")
    print(f"Result: [{status}] {result['message']}")
    print(f"Remaining Seats: {movie.available_seats}")
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
