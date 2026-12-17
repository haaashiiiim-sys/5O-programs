balance = 5000

while True:
    print("\n----- MINI ATM -----")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Current Balance: ₹", balance)

    elif choice == 2:
        amount = float(input("Enter deposit amount: "))

        if amount > 0:
            balance = balance + amount
            print("Amount deposited successfully")
            print("Current Balance: ₹", balance)
        else:
            print("Invalid deposit amount")

    elif choice == 3:
        amount = float(input("Enter withdrawal amount: "))

        if amount > 0 and amount <= balance:
            balance = balance - amount
            print("Withdrawal successful")
            print("Remaining Balance: ₹", balance)
        else:
            print("Invalid amount or insufficient balance")

    elif choice == 4:
        print("Thank you for using Mini ATM!")
        break

    else:
        print("Invalid choice")
