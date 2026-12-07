"""Automated acceptance tests for the Movie Ticket Booking System.

Uses pytest-bdd to bind Gherkin Given/When/Then scenarios in
`movie_booking.feature` exclusively to the Application Driver Layer
(`BookingDriver`). No internal domain classes are imported here.
"""

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from drivers.booking_driver import BookingDriver

scenarios("movie_booking.feature")


@pytest.fixture
def driver() -> BookingDriver:
    """Provide a clean Application Driver instance for each scenario."""
    return BookingDriver()


# --- Given steps ---


@given(parsers.parse('a movie "{title}" has {seats:d} available seats'))
def setup_movie(driver: BookingDriver, title: str, seats: int) -> None:
    driver.create_movie(title, seats)


@given(parsers.parse('a customer "{name}" is {age:d} years old'))
def setup_customer(driver: BookingDriver, name: str, age: int) -> None:
    driver.create_customer(name, age)


# --- When steps ---


@when(parsers.re(r"the customer books (?P<count>-?\d+) tickets?"))
def customer_books_tickets(driver: BookingDriver, count: str) -> None:
    driver.book_tickets(int(count))


# --- Then steps ---


@then("the booking is successful")
def verify_booking_successful(driver: BookingDriver) -> None:
    assert driver.is_booking_successful() is True
    assert driver.get_booking_message() == "Booking successful"


@then(parsers.parse('the booking is rejected with reason "{expected_reason}"'))
def verify_booking_rejected(driver: BookingDriver, expected_reason: str) -> None:
    assert driver.is_booking_rejected() is True
    assert driver.get_booking_message() == expected_reason


@then(parsers.re(r"(?P<expected_seats>\d+) seats? remain available"))
def verify_remaining_seats(driver: BookingDriver, expected_seats: str) -> None:
    assert driver.get_remaining_seats() == int(expected_seats)
