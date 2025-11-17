# ============================
#    THEATRE BOOKING SYSTEM
#       IDLE 11 VERSION
# ============================

import time

# Create seat structure
rows = ["A", "B", "C", "D", "E", "F"]
seats_per_row = 10

# Dictionary to store bookings
# Example: {"A1": "John", "B3": "Emma"}
booked_seats = {}


# ----------------------------
# Display seats
# ----------------------------
def show_seats():
    print("\n====== SEATING CHART ======")
    for row in rows:
        row_display = ""
        for num in range(1, seats_per_row + 1):
            seat_id = f"{row}{num}"
            if seat_id in booked_seats:
                row_display += "[X]"   # Booked
            else:
                row_display += f"[{num}]"
        print(f"{row}: {row_display}")
    print("[X] = booked")


# ----------------------------
# Book a seat
# ----------------------------
def book_seat():
    print("\n--- BOOK A SEAT ---")
    name = input("Enter your name: ")
    row = input("Enter row (A-F): ").upper()
    number = input("Enter seat number (1-10): ")

    seat_id = f"{row}{number}"

    if row not in rows:
        print("Invalid row.")
        return

    if not number.isdigit() or not (1 <= int(number) <= seats_per_row):
        print("Invalid seat number.")
        return

    if seat_id in booked_seats:
        print(f"Seat {seat_id} is already booked.")
    else:
        booked_seats[seat_id] = name
        print(f"✔ Seat {seat_id} successfully booked for {name}!")


# ----------------------------
# Cancel booking
# ----------------------------
def cancel_booking():
    print("\n--- CANCEL BOOKING ---")
    row = input("Enter row (A-F): ").upper()
    number = input("Enter seat number (1-10): ")

    seat_id = f"{row}{number}"

    if seat_id in booked_seats:
        del booked_seats[seat_id]
        print(f"✔ Booking for seat {seat_id} has been canceled.")
    else:
        print("No booking found for that seat.")


# ----------------------------
# Show all bookings
# ----------------------------
def show_bookings():
    print("\n====== CURRENT BOOKINGS ======")
    if len(booked_seats) == 0:
        print("No seats booked yet.")
    else:
        for seat, name in booked_seats.items():
            print(f"{seat} → {name}")


# ----------------------------
# Main menu
# ----------------------------
def menu():
    while True:
        print("""
==========================
     THEATRE SYSTEM
==========================
1. View Seats
2. Book a Seat
3. Cancel a Booking
4. Show All Bookings
5. Exit
""")
        choice = input("Choose an option: ")

        if choice == "1":
            show_seats()
        elif choice == "2":
            book_seat()
        elif choice == "3":
            cancel_booking()
        elif choice == "4":
            show_bookings()
        elif choice == "5":
            print("Exiting... Goodbye!")
            time.sleep(1)
            break
        else:
            print("Invalid choice, please try again.")

        time.sleep(1)


# Start program
menu()
