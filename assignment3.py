
#Basic ATM Simulation

#Predefined PIN and balance
correct_pin = "1234"
balance = 10000  # Initial balance

#Login
pin = input("Enter your 4-digit PIN: ")

if pin == correct_pin:
    while True:
        print("\n--- ATM Menu ---")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            print(f"Your current balance is ₦{balance:.2f}")
        
        elif choice == "2":
            amount = float(input("Enter amount to deposit: "))
            balance += amount
            print(f"₦{amount:.2f} deposited successfully. New balance: ₦{balance:.2f}")
        
        elif choice == "3":
            amount = float(input("Enter amount to withdraw: "))
            if amount <= balance:
                balance -= amount
                print(f"₦{amount:.2f} withdrawn successfully. Remaining balance: ₦{balance:.2f}")
            else:
                print("Insufficient balance!")
        
        elif choice == "4":
                print("Session ended. Thank you!")
                break
        else:
                print("Invalid option.")
    else:
         print("Incorrect PIN.")
else:
    print("Account not found.")

