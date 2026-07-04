import random
import datetime

class BankAccount:
    def __init__(self, name, pin):
        self.name = name
        self.pin = pin
        self.account_number = random.randint(10000, 99999)
        self.balance = 0
        self.transactions = []

    def deposit(self, amount):
        self.balance += amount
        self.transactions.append(
            f"{datetime.datetime.now()} - Deposited ₹{amount}"
        )

    def withdraw(self, amount):
        if amount > self.balance:
            print("❌ Insufficient balance!")
            return
        self.balance -= amount
        self.transactions.append(
            f"{datetime.datetime.now()} - Withdrawn ₹{amount}"
        )

    def get_balance(self):
        return self.balance

    def print_transactions(self):
        print("\n📜 Transaction History:")
        for t in self.transactions:
            print(t)


class BankSystem:
    def __init__(self):
        self.accounts = {}

    def create_account(self, name, pin):
        account = BankAccount(name, pin)
        self.accounts[account.account_number] = account
        print(f"\n✅ Account created successfully!")
        print(f"👤 Name: {name}")
        print(f"🏦 Account Number: {account.account_number}")
        return account.account_number

    def login(self, acc_no, pin):
        account = self.accounts.get(acc_no)
        if account and account.pin == pin:
            return account
        return None


# MAIN MENU 

def main():
    bank = BankSystem()

    while True:
        print("\n===== 🏦 BANK MENU =====")
        print("1. Create Account")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter name: ")
            pin = input("Set 4-digit PIN: ")
            bank.create_account(name, pin)

        elif choice == "2":
            try:
                acc_no = int(input("Enter account number: "))
                pin = input("Enter PIN: ")

                user = bank.login(acc_no, pin)

                if user:
                    print(f"\n👋 Welcome {user.name}!")
                    
                    while True:
                        print("\n--- ACCOUNT MENU ---")
                        print("1. Deposit")
                        print("2. Withdraw")
                        print("3. Balance Check")
                        print("4. Transaction History")
                        print("5. Logout")

                        op = input("Enter option: ")

                        if op == "1":
                            amt = float(input("Enter amount: "))
                            user.deposit(amt)
                            print("✅ Deposited successfully")

                        elif op == "2":
                            amt = float(input("Enter amount: "))
                            user.withdraw(amt)

                        elif op == "3":
                            print(f"💰 Balance: ₹{user.get_balance()}")

                        elif op == "4":
                            user.print_transactions()

                        elif op == "5":
                            print("👋 Logged out")
                            break

                        else:
                            print("❌ Invalid option")

                else:
                    print("❌ Invalid account number or PIN")

            except ValueError:
                print("❌ Invalid input format")

        elif choice == "3":
            print("🙏 Thank you for using Banking System")
            break

        else:
            print("❌ Invalid choice")


if __name__ == "__main__":
        main()