class User:
    def __init__(self, name, email, role="user"):
        self.name = name
        self.email = email
        self.role = role


class Flight:
    def __init__(self, source, destination, seats, price):
        self.source = source
        self.destination = destination
        self.seats = seats
        self.price = price


class Booking:
    def __init__(self, user_id, flight_id, status="booked"):
        self.user_id = user_id
        self.flight_id = flight_id
        self.status = status
