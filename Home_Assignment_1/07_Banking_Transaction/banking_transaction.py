# Banking Transaction System

# Account details
valid_account = "ACC101"
sender_balance = 10000
receiver_balance = 5000

# 1. Validate Account
account = input("Enter sender account number: ")

if account == valid_account:
    print("Account validated successfully!")

    # 2. Check Balance
    print("Current Balance: Rs.", sender_balance)

    # 3. Transfer Money
    amount = float(input("Enter amount to transfer: Rs. "))

    if amount > 0 and amount <= sender_balance:
        sender_balance = sender_balance - amount
        receiver_balance = receiver_balance + amount

        print("Money transferred successfully!")

        # 4. Update Both Accounts
        print("\nUpdated Sender Balance: Rs.", sender_balance)
        print("Updated Receiver Balance: Rs.", receiver_balance)

    else:
        print("Insufficient balance!")

else:
    print("Invalid account!")