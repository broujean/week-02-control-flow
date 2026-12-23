import math


def main():
    balance = 1000.0

    while True:
        print("\n===== ATM MENU =====")
        print("1. Check balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Quit")

        choice = input("Select an option: ")

        if choice == "1":
            print(f"Your balance is ${balance:.2f}")

        elif choice == "2" or choice == "3":

            try:
                amount = float(input("Enter amount: "))
            except ValueError:
                print("Please enter a valid amount.")
                continue

            if amount <= 0 or not math.isfinite(amount):
                print("Amount must be a positive, finite number.")
                continue

            if choice == "2":
                balance += amount
                print("Deposit successful.")
                print(f"New balance: ${balance:.2f}")

            elif amount > balance:
                print("Insufficient funds.")

            else:
                balance -= amount
                print("Withdrawal successful.")
                print(f"New balance: ${balance:.2f}")

        elif choice == "4":
            print("Thank you for using the ATM.")
            break

        else:
            print("Invalid option. Please choose 1 to 4.")


if __name__ == "__main__":
    main()