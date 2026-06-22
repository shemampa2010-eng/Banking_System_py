class BankAccount:
    def __init__(self, person_name, account_number, balance):
        self.person_name = person_name
        self.account_number = account_number
        self.balance = balance

    def display_info(self):
        print("\n--- Account Information ---")
        print("Name:", self.person_name)
        print("Account Number:", self.account_number)
        print("Balance:", self.balance)

    def deposit(self, amount):
        self.balance += amount
        print(amount, "deposited successfully.")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(amount, "withdrawn successfully.")
        else:
            print("Insufficient balance.")

    def check_balance(self):
        print("Current Balance:", self.balance)


account1 = BankAccount("Pablo", "123456", 1000)

while True:
    print("\n--- Bank Menu ---")
    print("1. Display Account Information")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        account1.display_info()

    elif choice == "2":
        try:
            amount = float(input("Enter deposit amount: "))
            account1.deposit(amount)
        except ValueError:
            print("Invalid amount. Please enter a number.")

    elif choice == "3":
        try:
            amount = float(input("Enter withdrawal amount: "))
            account1.withdraw(amount)
        except ValueError:
            print("Invalid amount. Please enter a number.")

    elif choice == "4":
        account1.check_balance()

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")