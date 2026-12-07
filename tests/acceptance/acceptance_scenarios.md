# Acceptance Test Scenarios — Movie Ticket Booking System

These scenarios specify the automated acceptance criteria implemented in
`tests/acceptance/movie_booking.feature` and executed via `pytest-bdd` through
the Application Driver Layer (`drivers/booking_driver.py`).

## Business Rules Coverage

| Rule | Description | Covered By Scenarios |
| --- | --- | --- |
| Rule 1 | Customers must be at least 13 years old to book tickets | Scenarios 2, 4 |
| Rule 2 | Ticket quantity must be greater than zero | Scenarios 5, 6 |
| Rule 3 | Customers cannot book more tickets than available seats | Scenarios 3, 7 |
| Rule 4 | Successful bookings reduce the available seat count | Scenarios 1, 2, 3 |
| Rule 5 | Sold-out movies cannot accept additional bookings | Scenarios 3, 8 |

## Gherkin Scenarios (Given / When / Then)

### Scenario 1: Successful ticket booking reduces available seats *(Success)*
```gherkin
Given a movie "The Batman" has 20 available seats
And a customer "Alice" is 25 years old
When the customer books 2 tickets
Then the booking is successful
And 18 seats remain available
```

### Scenario 2: Customer at minimum age requirement successfully books tickets *(Success)*
```gherkin
Given a movie "Dune" has 10 available seats
And a customer "Jordan" is 13 years old
When the customer books 3 tickets
Then the booking is successful
And 7 seats remain available
```

### Scenario 3: Booking all remaining seats succeeds and sells out the movie *(Success)*
```gherkin
Given a movie "Interstellar" has 4 available seats
And a customer "Maya" is 30 years old
When the customer books 4 tickets
Then the booking is successful
And 0 seats remain available
```

### Scenario 4: Underage customer cannot book tickets *(Failure)*
```gherkin
Given a movie "The Batman" has 20 available seats
And a customer "Tim" is 12 years old
When the customer books 1 ticket
Then the booking is rejected with reason "Customer does not meet age requirement"
And 20 seats remain available
```

### Scenario 5: Zero ticket quantity is rejected *(Failure)*
```gherkin
Given a movie "The Batman" has 20 available seats
And a customer "Alice" is 25 years old
When the customer books 0 tickets
Then the booking is rejected with reason "Invalid ticket quantity"
And 20 seats remain available
```

### Scenario 6: Negative ticket quantity is rejected *(Failure)*
```gherkin
Given a movie "The Batman" has 20 available seats
And a customer "Alice" is 25 years old
When the customer books -3 tickets
Then the booking is rejected with reason "Invalid ticket quantity"
And 20 seats remain available
```

### Scenario 7: Booking more tickets than available seats is rejected *(Failure)*
```gherkin
Given a movie "Inception" has 5 available seats
And a customer "Sam" is 22 years old
When the customer books 8 tickets
Then the booking is rejected with reason "Not enough seats available"
And 5 seats remain available
```

### Scenario 8: Sold-out movie cannot accept additional bookings *(Failure)*
```gherkin
Given a movie "Avatar" has 0 available seats
And a customer "Priya" is 28 years old
When the customer books 1 ticket
Then the booking is rejected with reason "Movie sold out"
And 0 seats remain available
```
