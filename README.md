Overview

A CLI-based Airline Reservation System developed using Python, SQLite, and Object-Oriented Programming.
The application supports role-based access control (RBAC) to distinguish between admin and user operations, ensuring secure and realistic airline booking workflows.

 Features
 User (Passenger)

Register as a user

Search available flights

Book flights with seat availability checks

Cancel existing bookings

 Admin

Register as admin

Add new flights

Manage seat inventory

 Role-Based Access Control (RBAC)

Admin-only actions: Add flights

User-only actions: Book and cancel flights

User roles are stored in the database and validated before performing sensitive operations

 Database Design

The system uses a normalized relational database with the following tables:

users (id, name, email, role)

flights (id, source, destination, seats, price)

bookings (id, user_id, flight_id, status)

✔ Email uniqueness enforced using database constraints
✔ Foreign key relationships ensure data integrity

 Technologies Used

Python

SQLite (sqlite3)

SQL

Object-Oriented Programming

CLI Application

 How to Run
python main.py

 Sample Workflow

Register admin and user accounts

Admin adds flight details

User searches and books a flight

User cancels booking if required

 Key Learnings

Implemented role-based access control (RBAC)

Designed relational database schemas with constraints

Applied separation of concerns using service and data layers

Handled database integrity errors gracefully

Built an end-to-end backend system using Python and SQL

 Future Enhancements

Login system instead of manual user ID input

Booking ownership validation

Payment gateway simulation

Web interface using Flask