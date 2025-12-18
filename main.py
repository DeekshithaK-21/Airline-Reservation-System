from db import create_tables
from services import (
    add_user, add_flight,
    view_flights, search_flights,
    book_flight, cancel_booking,
    get_user_role
)

create_tables()

def main_menu():
    print("\n--- Airline Reservation System ---")
    print("1. Register User")
    print("2. Add Flight (Admin)")
    print("3. View All Flights")
    print("4. Search Flights")
    print("5. Book Flight")
    print("6. Cancel Booking")
    print("7. Exit")


while True:
    main_menu()
    try:
        choice = int(input("Enter choice: "))

        if choice == 1:
            name = input("Name: ")
            email = input("Email: ")
            role = input("Role (admin/user): ")

            success = add_user(name, email, role)
            if success:
                print("✅ User registered successfully.")
            else:
                print("❌ Email already exists. Try another email.")

        elif choice == 2:
            admin_id = int(input("Enter Admin User ID: "))
            role = get_user_role(admin_id)

            if role != "admin":
                print("❌ Access Denied: Admins only can add flights.")
            else:
                source = input("Source: ")
                destination = input("Destination: ")
                seats = int(input("Seats: "))
                price = float(input("Price: "))
                add_flight(source, destination, seats, price)
                print("✅ Flight added successfully.")

        elif choice == 3:
            flights = view_flights()
            for f in flights:
                print(f)

        elif choice == 4:
            source = input("Source: ")
            destination = input("Destination: ")
            results = search_flights(source, destination)
            if results:
                for r in results:
                    print(r)
            else:
                print("No flights found.")

        elif choice == 5:
            user_id = int(input("Enter User ID: "))
            role = get_user_role(user_id)

            if role != "user":
                print("❌ Only users can book flights.")
            else:
                flight_id = int(input("Enter Flight ID: "))
                if book_flight(user_id, flight_id):
                    print("✅ Booking successful.")
                else:
                    print("❌ Booking failed. No seats available.")

        elif choice == 6:
            user_id = int(input("Enter User ID: "))
            role = get_user_role(user_id)

            if role != "user":
                print("❌ Only users can cancel bookings.")
            else:
                booking_id = int(input("Enter Booking ID: "))
                if cancel_booking(booking_id):
                    print("✅ Booking cancelled.")
                else:
                    print("❌ Invalid booking ID.")

        elif choice == 7:
            print("Exiting system...")
            break

        else:
            print("Invalid choice.")

    except ValueError:
        print("Please enter valid input.")
