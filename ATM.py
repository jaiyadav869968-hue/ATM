class Account:
    def __init__(self, initial_balance=0):
        self.balance = initial_balance


class Transaction:
    def __init__(self):
        self.history = []

    def add_transaction(self, message):
        self.history.append(message)

    def get_statement(self):
        return self.history


class ATMService:
    def __init__(self):
        self.account = Account(1000)  # Initial balance
        self.transaction = Transaction()

    def display_balance(self):
        return self.account.balance

    def deposit(self, amount):
        if amount > 0:
            self.account.balance += amount
            self.transaction.add_transaction(f"Deposited ₹{amount}")
            return "Deposit successful"
        return "Invalid amount"

    def withdraw(self, amount):
        if amount <= 0:
            return "Invalid amount"
        elif amount > self.account.balance:
            return "Insufficient balance"
        else:
            self.account.balance -= amount
            self.transaction.add_transaction(f"Withdrawn ₹{amount}")
            return "Withdrawal successful"

    def get_statement(self):
        return self.transaction.get_statement()


def main():
    atm = ATMService()

    while True:
        print("\n===== ATM MENU =====")
        print("1. Display Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Show Statement")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print(f"Current Balance: ₹{atm.display_balance()}")

        elif choice == "2":
            amount = float(input("Enter amount to deposit: "))
            print(atm.deposit(amount))

        elif choice == "3":
            amount = float(input("Enter amount to withdraw: "))
            print(atm.withdraw(amount))

        elif choice == "4":
            statement = atm.get_statement()
            print("\nTransaction Statement:")
            if not statement:
                print("No transactions yet.")
            else:
                for i, record in enumerate(statement, 1):
                    print(f"{i}. {record}")

        elif choice == "5":
            print("Thank you for using ATM!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()