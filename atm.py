class ATM:

    def __init__(self):
        self.pin = ''
        self.balance = 0
        self.show_menu()

    def show_menu(self):
        user_choice = input("""
Hi! How can I help you?

1. Press 1 to create a PIN
2. Press 2 to change your PIN
3. Press 3 to check your balance
4. Press 4 to withdraw money
5. Press anything else to exit
""")

        if user_choice == '1':
            self.create_pin()

        elif user_choice == '2':
            self.change_pin()

        elif user_choice == '3':
            self.check_balance()

        elif user_choice == '4':
            self.withdraw_money()

        else:
            print("Thank you for using the ATM.")
            exit()

    def create_pin(self):
        self.pin = input("Enter your new PIN: ")
        self.balance = int(input("Enter initial balance: "))
        print("PIN created successfully.")
        self.show_menu()

    def change_pin(self):
        old_pin = input("Enter your old PIN: ")

        if old_pin == self.pin:
            self.pin = input("Enter your new PIN: ")
            print("PIN changed successfully.")
        else:
            print("Incorrect PIN. Cannot change PIN.")

        self.show_menu()

    def check_balance(self):
        entered_pin = input("Enter your PIN: ")

        if entered_pin == self.pin:
            print("Your current balance is:", self.balance)
        else:
            print("Incorrect PIN.")

        self.show_menu()

    def withdraw_money(self):
        entered_pin = input("Enter your PIN: ")

        if entered_pin == self.pin:
            amount = int(input("Enter amount to withdraw: "))

            if amount <= self.balance:
                self.balance -= amount
                print("Please collect your cash.")
            else:
                print("Insufficient balance.")
        else:
            print("Incorrect PIN.")

        self.show_menu()
