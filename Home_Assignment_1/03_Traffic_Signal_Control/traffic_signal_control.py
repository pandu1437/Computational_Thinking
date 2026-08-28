# Traffic Signal Control System

traffic = input("Enter traffic level (high/low): ").lower()
emergency = input("Is there an emergency vehicle? (yes/no): ").lower()

# Give priority to emergency vehicle
if emergency == "yes":
    print("Emergency vehicle detected!")
    print("GREEN SIGNAL given immediately.")

# Change signal timing based on traffic
else:
    if traffic == "high":
        print("High traffic detected.")
        print("Green signal time: 60 seconds")

    elif traffic == "low":
        print("Low traffic detected.")
        print("Green signal time: 30 seconds")

    else:
        print("Invalid traffic level")