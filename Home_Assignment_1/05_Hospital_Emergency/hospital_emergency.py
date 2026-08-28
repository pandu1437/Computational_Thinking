# Hospital Emergency System

# 1. Detect Emergency
emergency = input("Is this an emergency? (yes/no): ").lower()

if emergency == "yes":

    # 2. Register Patient
    patient_name = input("Enter patient name: ")
    print("\nPatient registered successfully!")
    print("Patient Name:", patient_name)

    # 3. Check Available Doctor and Bed
    doctor = input("Is a doctor available? (yes/no): ").lower()
    bed = input("Is a bed available? (yes/no): ").lower()

    # 4. Give Emergency Response
    if doctor == "yes" and bed == "yes":
        print("\nEmergency Response:")
        print("Doctor assigned!")
        print("Bed assigned!")
        print("Emergency treatment started.")

    elif doctor == "no":
        print("\nEmergency Response:")
        print("No doctor currently available!")

    elif bed == "no":
        print("\nEmergency Response:")
        print("No bed currently available!")

else:
    print("This is not an emergency case.")