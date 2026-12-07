"""Allow running the package via `python -m movie_booking`."""

import sys

from movie_booking.cli import main

if __name__ == "__main__":
    sys.exit(main())
