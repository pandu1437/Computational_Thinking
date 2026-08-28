# ATM System - 4 Operations Only

correct_pin = "1234"
balance = 10000

# 1. Immediate PIN Verification
pin = input("Enter your PIN: ")

if pin == correct_pin:
    print("PIN Verified Successfully!")

    # 2. Check Balance
    print("Current Balance: Rs.", balance)

    # 3. Process Withdrawal
    amount = float(input("Enter withdrawal amount: Rs. "))

    if amount <= balance and amount > 0:
        balance = balance - amount
        print("Withdrawal Processed Successfully!")

        # 4. Dispense Cash
        print("Cash Dispensed: Rs.", amount)
        print("Remaining Balance: Rs.", balance)

    else:
        print("Insufficient Balance!")

else:
    print("Invalid PIN! Access Denied.")