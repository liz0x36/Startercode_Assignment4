Feature: Movie Ticket Booking
  As a movie theater operator
  I want ticket bookings to enforce age, quantity, and seat availability rules
  So that valid bookings succeed and invalid bookings are consistently rejected

  Scenario: Successful ticket booking reduces available seats
    Given a movie "The Batman" has 20 available seats
    And a customer "Alice" is 25 years old
    When the customer books 2 tickets
    Then the booking is successful
    And 18 seats remain available

  Scenario: Customer at minimum age requirement successfully books tickets
    Given a movie "Dune" has 10 available seats
    And a customer "Jordan" is 13 years old
    When the customer books 3 tickets
    Then the booking is successful
    And 7 seats remain available

  Scenario: Booking all remaining seats succeeds and sells out the movie
    Given a movie "Interstellar" has 4 available seats
    And a customer "Maya" is 30 years old
    When the customer books 4 tickets
    Then the booking is successful
    And 0 seats remain available

  Scenario: Underage customer cannot book tickets
    Given a movie "The Batman" has 20 available seats
    And a customer "Tim" is 12 years old
    When the customer books 1 ticket
    Then the booking is rejected with reason "Customer does not meet age requirement"
    And 20 seats remain available

  Scenario: Zero ticket quantity is rejected
    Given a movie "The Batman" has 20 available seats
    And a customer "Alice" is 25 years old
    When the customer books 0 tickets
    Then the booking is rejected with reason "Invalid ticket quantity"
    And 20 seats remain available

  Scenario: Negative ticket quantity is rejected
    Given a movie "The Batman" has 20 available seats
    And a customer "Alice" is 25 years old
    When the customer books -3 tickets
    Then the booking is rejected with reason "Invalid ticket quantity"
    And 20 seats remain available

  Scenario: Booking more tickets than available seats is rejected
    Given a movie "Inception" has 5 available seats
    And a customer "Sam" is 22 years old
    When the customer books 8 tickets
    Then the booking is rejected with reason "Not enough seats available"
    And 5 seats remain available

  Scenario: Sold-out movie cannot accept additional bookings
    Given a movie "Avatar" has 0 available seats
    And a customer "Priya" is 28 years old
    When the customer books 1 ticket
    Then the booking is rejected with reason "Movie sold out"
    And 0 seats remain available
