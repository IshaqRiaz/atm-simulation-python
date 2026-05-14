class ATM:
    def __init__(self, balance=0):
        self.balance = balance

    def check_balance(self):
        print(f"Your current balance is: {self.balance}")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"{amount} deposited successfully.")
        else:
            print("Invalid deposit amount!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount!")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            print(f"{amount} withdrawn successfully.")


class ATMController:
    def __init__(self):
        self.atm = ATM(0000)  # Initial balance

    def menu(self):
        while True:
            print("\n--- ATM Menu ---")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Exit")

            choice = input("Enter your choice: ")

            if choice == '1':
                self.atm.check_balance()

            elif choice == '2':
                amount = float(input("Enter amount to deposit: "))
                self.atm.deposit(amount)

            elif choice == '3':
                amount = float(input("Enter amount to withdraw: "))
                self.atm.withdraw(amount)

            elif choice == '4':
                print("Thank you for using ATM!")
                break

            else:
                print("Invalid choice! Try again.")


# Run program
controller = ATMController()
controller.menu()
