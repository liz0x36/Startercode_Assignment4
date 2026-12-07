# Movie Ticket Booking System

**Course:** Software Quality III: Build and Release (CSCN73010) — Assignment 4  
**Author:** Liv Greenwood

A packaged Python application implementing a Movie Ticket Booking System with distributable Source (`.tar.gz`) and Wheel (`.whl`) packages and automated BDD acceptance tests using an Application Driver Layer.

## Business Rules

1. Customers must be at least 13 years old to book tickets.
2. Ticket quantity must be greater than zero.
3. Customers cannot book more tickets than available seats.
4. Successful bookings reduce the available seat count.
5. Sold-out movies cannot accept additional bookings.

## Project Structure

```text
Startercode_Assignment4/
├── pyproject.toml
├── README.md
├── src/
│   └── movie_booking/
│       ├── __init__.py
│       ├── __main__.py
│       ├── booking_system.py
│       ├── cli.py
│       ├── customer.py
│       └── movie.py
├── drivers/
│   ├── __init__.py
│   └── booking_driver.py
└── tests/
    ├── unit/
    │   └── test_booking.py
    └── acceptance/
        ├── acceptance_scenarios.md
        ├── movie_booking.feature
        └── test_booking_acceptance.py
```

## Packaging Commands

```powershell
# 1. Install build tool
python -m pip install --upgrade pip build

# 2. Build Source Distribution (.tar.gz) and Wheel (.whl)
python -m build

# 3. Create and activate a clean virtual environment
python -m venv clean_env
.\clean_env\Scripts\Activate.ps1

# 4. Install the built wheel package
pip install dist\movie_booking_system-1.0.0-py3-none-any.whl

# 5. Execute the installed package
movie-booking
movie-booking --movie "The Batman" --seats 20 --customer "Alice" --age 25 --tickets 2
```

## Running Automated Tests

```powershell
# Install development/test dependencies
pip install -e ".[dev]"

# Run all unit and automated acceptance tests
pytest -v
```
