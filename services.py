from db import get_connection

# ---------- USER SERVICES ----------

import sqlite3

def add_user(name, email, role="user"):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            "INSERT INTO users (name, email, role) VALUES (?, ?, ?)",
            (name, email, role)
        )
        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


# ---------- USER ROLES ----------

def get_user_role(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT role FROM users WHERE id = ?", (user_id,))
    result = cur.fetchone()

    conn.close()
    return result[0] if result else None

# ---------- FLIGHT SERVICES ----------

def add_flight(source, destination, seats, price):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO flights (source, destination, seats, price) VALUES (?, ?, ?, ?)",
        (source, destination, seats, price)
    )

    conn.commit()
    conn.close()


def view_flights():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM flights")
    flights = cur.fetchall()

    conn.close()
    return flights


def search_flights(source, destination):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM flights WHERE source=? AND destination=? AND seats > 0",
        (source, destination)
    )

    results = cur.fetchall()
    conn.close()
    return results


# ---------- BOOKING SERVICES ----------

def book_flight(user_id, flight_id):
    conn = get_connection()
    cur = conn.cursor()

    # check seat availability
    cur.execute("SELECT seats FROM flights WHERE id=?", (flight_id,))
    result = cur.fetchone()

    if not result or result[0] <= 0:
        conn.close()
        return False

    # reduce seat count
    cur.execute(
        "UPDATE flights SET seats = seats - 1 WHERE id=?",
        (flight_id,)
    )

    # create booking
    cur.execute(
        "INSERT INTO bookings (user_id, flight_id, status) VALUES (?, ?, 'booked')",
        (user_id, flight_id)
    )

    conn.commit()
    conn.close()
    return True


def cancel_booking(booking_id):
    conn = get_connection()
    cur = conn.cursor()

    # get flight id
    cur.execute(
        "SELECT flight_id FROM bookings WHERE id=? AND status='booked'",
        (booking_id,)
    )
    result = cur.fetchone()

    if not result:
        conn.close()
        return False

    flight_id = result[0]

    # update booking
    cur.execute(
        "UPDATE bookings SET status='cancelled' WHERE id=?",
        (booking_id,)
    )

    # increase seat count
    cur.execute(
        "UPDATE flights SET seats = seats + 1 WHERE id=?",
        (flight_id,)
    )

    conn.commit()
    conn.close()
    return True
