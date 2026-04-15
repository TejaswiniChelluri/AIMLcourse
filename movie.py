# Movie Theatre Booking System

TOTAL_SEATS = 350
available_seats = TOTAL_SEATS

total_bookings = 0
tickets_sold = 0
rejected_bookings = 0

while True:
    print(f"\nAvailable seats: {available_seats}")
    tickets = int(input("Enter number of tickets (0 to exit): "))

    # Exit condition
    if tickets == 0:
        break

    # Validate ticket count
    if tickets < 1 or tickets > 15:
        print("INVALID INPUT - You can book between 1 and 15 tickets only")
        rejected_bookings += 1
        continue

    # Check seat availability
    if tickets > available_seats:
        print("BOOKING REJECTED - Not enough seats available")
        rejected_bookings += 1
        continue

    ages = []
    valid = True

    # Input ages
    for i in range(tickets):
        age = int(input(f"Enter age for person {i+1}: "))
        ages.append(age)

        # Age restriction check
        if age < 12:
            valid = False

    # Booking decision
    if not valid:
        print("BOOKING REJECTED - Age restriction")
        rejected_bookings += 1
        continue

    # Confirm booking
    print(f"BOOKING CONFIRMED - {tickets} tickets")
    total_bookings += 1
    tickets_sold += tickets
    available_seats -= tickets

    # Stop if theatre is full
    if available_seats == 0:
        print("Theatre is now FULL")
        break


# Final Report
print("\n----- FINAL REPORT -----")
print("Total Bookings:", total_bookings)
print("Total Tickets Sold:", tickets_sold)
print("Rejected Bookings:", rejected_bookings)
print("Remaining Seats:", available_seats)
