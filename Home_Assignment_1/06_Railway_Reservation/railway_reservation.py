# Railway Reservation System

# Available seats
available_seats = 10

# 1. Check Seat Availability
print("Available Seats:", available_seats)

# Passenger details
passenger_name = input("Enter passenger name: ")
seats_required = int(input("Enter number of seats required: "))

# 2. Reserve Seat
if seats_required <= available_seats and seats_required > 0:
    print("\nSeat reserved successfully!")
    print("Passenger:", passenger_name)
    print("Seats Reserved:", seats_required)

    # 3. Update Seat Immediately
    available_seats = available_seats - seats_required

    print("Updated Available Seats:", available_seats)

else:
    print("\nSeats not available!")