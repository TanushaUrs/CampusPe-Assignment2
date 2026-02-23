# Q10: ATM Simulator 

try:
    # Step 1: Initialize balance and history list
    balance = 10000
    transaction_history = []  # This will store all transactions

    while True:
        # Step 2: Display menu
        print("\n=== ATM MENU ===")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transaction History")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        # Step 3: Check balance
        if choice == 1:
            print("Current Balance: ₹", balance)

        # Step 4: Deposit money
        elif choice == 2:
            deposit_amount = float(input("Enter amount to deposit: "))

            if deposit_amount > 0:
                balance += deposit_amount
                print("Deposit successful!")
                print("New Balance: ₹", balance)

                # Save transaction
                transaction_history.append(f"Deposited ₹{deposit_amount}")
            else:
                print("Invalid deposit amount!")

        # Step 5: Withdraw money
        elif choice == 3:
            withdraw_amount = float(input("Enter amount to withdraw: "))

            if withdraw_amount > balance:
                print("Insufficient balance!")
            elif balance - withdraw_amount < 500:
                print("Minimum balance of ₹500 must be maintained!")
            elif withdraw_amount <= 0:
                print("Invalid withdrawal amount!")
            else:
                balance -= withdraw_amount
                print("Withdrawal successful!")
                print("New Balance: ₹", balance)

                # Save transaction
                transaction_history.append(f"Withdrew ₹{withdraw_amount}")

        # Step 6: Show transaction history
        elif choice == 4:
            print("\n=== TRANSACTION HISTORY ===")

            if len(transaction_history) == 0:
                print("No transactions yet.")
            else:
                for i, transaction in enumerate(transaction_history, start=1):
                    print(f"{i}. {transaction}")

        # Step 7: Exit
        elif choice == 5:
            print("Thank you for using ATM!")
            break

        else:
            print("Invalid choice! Please select from menu.")

# Step 8: Handle invalid input
except ValueError:
    print("Invalid input! Please enter correct numeric values.")