# Name: Somya Kapoor
# Roll Number: RU-25-11441
# Unit: 3
# Question: 3.1
# Program: Multi-Account Banking Application


class BankAccount:

    # Class Variables
    total_accounts = 0
    interest_rate = 5.0

    # Constructor
    def __init__(self, account_number, name, balance=0):

        self._account_number = account_number
        self.name = name
        self.__balance = balance
        self.transaction_history = []

        BankAccount.total_accounts += 1

        self.transaction_history.append(
            f"Account created with balance Rs.{balance}"
        )

    # Static Method to Validate Account Number
    @staticmethod
    def validate_account(account_number):

        return (
            account_number.isdigit()
            and len(account_number) == 10
        )

    # Deposit Method
    def deposit(self, amount):

        if amount <= 0:
            print("Invalid deposit amount.")
            return

        self.__balance += amount

        self.transaction_history.append(
            f"Deposited Rs.{amount}"
        )

        print("Amount deposited successfully.")

    # Withdraw Method
    def withdraw(self, amount):

        if amount <= 0:
            print("Invalid withdrawal amount.")

        elif amount > self.__balance:
            print("Insufficient balance! Overdraft not allowed.")

        else:
            self.__balance -= amount

            self.transaction_history.append(
                f"Withdrawn Rs.{amount}"
            )

            print("Amount withdrawn successfully.")

    # Transfer Method
    def transfer(self, receiver, amount):

        if amount <= 0:
            print("Invalid transfer amount.")
            return

        if amount > self.__balance:
            print("Insufficient balance for transfer.")
            return

        self.__balance -= amount
        receiver.__balance += amount

        self.transaction_history.append(
            f"Transferred Rs.{amount} to {receiver.name}"
        )

        receiver.transaction_history.append(
            f"Received Rs.{amount} from {self.name}"
        )

        print("Money transferred successfully.")

    # Display Balance
    def display_balance(self):

        print("\nAccount Number:", self._account_number)
        print("Account Holder:", self.name)
        print("Available Balance: Rs.", self.__balance)

    # Display Transaction History
    def display_history(self):

        print("\nTransaction History:")

        for transaction in self.transaction_history:
            print("-", transaction)

    # Class Method to Update Interest Rate
    @classmethod
    def update_interest_rate(cls, rate):

        if rate >= 0:
            cls.interest_rate = rate
            print("Interest rate updated successfully.")

        else:
            print("Invalid interest rate.")

    # Display Bank Information
    @classmethod
    def bank_information(cls):

        print("\nTotal Accounts:", cls.total_accounts)
        print("Bank Interest Rate:", cls.interest_rate, "%")


# Main Program

accounts = {}

while True:

    print("\n========== BANKING SYSTEM ==========")

    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transfer Money")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Bank Information")
    print("9. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        account_number = input("Enter 10-digit Account Number: ")

        if not BankAccount.validate_account(account_number):

            print("Invalid account number!")

        elif account_number in accounts:

            print("Account already exists.")

        else:

            name = input("Enter Account Holder Name: ")

            balance = float(input("Enter Initial Balance: "))

            if balance < 0:
                print("Initial balance cannot be negative.")

            else:

                account = BankAccount(
                    account_number, name, balance
                )

                accounts[account_number] = account

                print("Account created successfully.")

    elif choice == "2":

        account_number = input("Enter Account Number: ")

        if account_number in accounts:

            amount = float(input("Enter Deposit Amount: "))

            accounts[account_number].deposit(amount)

        else:

            print("Account not found.")

    elif choice == "3":

        account_number = input("Enter Account Number: ")

        if account_number in accounts:

            amount = float(input("Enter Withdrawal Amount: "))

            accounts[account_number].withdraw(amount)

        else:

            print("Account not found.")

    elif choice == "4":

        sender = input("Enter Sender Account Number: ")
        receiver = input("Enter Receiver Account Number: ")

        if sender in accounts and receiver in accounts:

            if sender == receiver:
                print("Cannot transfer money to the same account.")

            else:

                amount = float(input("Enter Transfer Amount: "))

                accounts[sender].transfer(
                    accounts[receiver], amount
                )

        else:

            print("Invalid sender or receiver account.")

    elif choice == "5":

        account_number = input("Enter Account Number: ")

        if account_number in accounts:

            accounts[account_number].display_balance()

        else:

            print("Account not found.")

    elif choice == "6":

        account_number = input("Enter Account Number: ")

        if account_number in accounts:

            accounts[account_number].display_history()

        else:

            print("Account not found.")

    elif choice == "7":

        rate = float(input("Enter New Interest Rate: "))

        BankAccount.update_interest_rate(rate)

    elif choice == "8":

        BankAccount.bank_information()

    elif choice == "9":

        print("Thank you for using Banking System!")
        break

    else:

        print("Invalid choice! Please try again.")