"""Unit tests for the Movie Ticket Booking System core classes."""

from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


def test_successful_booking():
    movie = Movie("The Batman", 20)
    res = BookingSystem().book_ticket(Customer("John", 25), movie, 2)
    assert res["success"] is True
    assert res["tickets"] == 2
    assert movie.available_seats == 18


def test_underage_customer():
    movie = Movie("The Batman", 20)
    res = BookingSystem().book_ticket(Customer("Tim", 10), movie, 1)
    assert res["success"] is False
    assert res["message"] == "Customer does not meet age requirement"
    assert movie.available_seats == 20


def test_minimum_age_boundary():
    movie = Movie("Dune", 10)
    res = BookingSystem().book_ticket(Customer("Jordan", 13), movie, 2)
    assert res["success"] is True
    assert movie.available_seats == 8


def test_invalid_ticket_quantity():
    movie = Movie("The Batman", 20)
    res = BookingSystem().book_ticket(Customer("John", 25), movie, 0)
    assert res["success"] is False
    assert res["message"] == "Invalid ticket quantity"
    assert movie.available_seats == 20


def test_insufficient_seats():
    movie = Movie("Inception", 3)
    res = BookingSystem().book_ticket(Customer("Sam", 22), movie, 5)
    assert res["success"] is False
    assert res["message"] == "Not enough seats available"
    assert movie.available_seats == 3


def test_sold_out_movie():
    movie = Movie("Avatar", 0)
    res = BookingSystem().book_ticket(Customer("Priya", 28), movie, 1)
    assert res["success"] is False
    assert res["message"] == "Movie sold out"
    assert movie.available_seats == 0
