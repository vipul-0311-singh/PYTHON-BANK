import json
import random
from pathlib import Path


class Bank:
    database = "data.json"
    data = []

    # Load data
    try:
        if Path(database).exists():
            with open(database, "r") as file:
                data = json.load(file)
        else:
            data = []
    except:
        data = []

    @staticmethod
    def save():
        with open(Bank.database, "w") as file:
            json.dump(Bank.data, file, indent=4)

    # -------- CREATE ACCOUNT --------
    def create_account(self):
        print("\n--- Create Account ---")

        name = input("Enter name: ")
        age = int(input("Enter age: "))
        email = input("Enter email: ")
        pin = input("Enter 4-digit PIN: ")

        if age < 18 or len(pin) != 4 or not pin.isdigit():
            print("❌ Invalid age or PIN")
            return

        account = {
            "name": name,
            "age": age,
            "email": email,
            "pin": pin,
            "accountNo": random.randint(100000000000, 999999999999),
            "balance": 0
        }

        Bank.data.append(account)
        Bank.save()

        print("✅ Account created successfully!")
        print("Your Account Number:", account["accountNo"])

    # -------- LOGIN --------
    def login(self):
        acc = int(input("Enter account number: "))
        pin = input("Enter PIN: ")

        for user in Bank.data:
            if user["accountNo"] == acc and user["pin"] == pin:
                return user

        print("❌ Invalid account number or PIN")
        return None

    # -------- DEPOSIT --------
    def deposit(self):
        print("\n--- Deposit ---")
        user = self.login()
        if user:
            amount = float(input("Enter amount: "))
            if amount <= 0:
                print("❌ Invalid amount")
                return

            user["balance"] += amount
            Bank.save()
            print("✅ Deposit successful")
            print("New Balance:", user["balance"])

    # -------- WITHDRAW --------
    def withdraw(self):
        print("\n--- Withdraw ---")
        user = self.login()
        if user:
            amount = float(input("Enter amount: "))
            if amount <= 0:
                print("❌ Invalid amount")
                return

            if amount > user["balance"]:
                print("❌ Insufficient balance")
            else:
                user["balance"] -= amount
                Bank.save()
                print("✅ Withdrawal successful")
                print("Remaining Balance:", user["balance"])

    # -------- DETAILS --------
    def details(self):
        print("\n--- Account Details ---")
        user = self.login()
        if user:
            for key, value in user.items():
                if key != "pin":
                    print(f"{key}: {value}")

    # -------- UPDATE --------
    def update_details(self):
        print("\n--- Update Details ---")
        user = self.login()
        if user:
            name = input("Enter new name (leave blank to skip): ")
            email = input("Enter new email (leave blank to skip): ")

            if name:
                user["name"] = name
            if email:
                user["email"] = email

            Bank.save()
            print("✅ Details updated")

    # -------- DELETE --------
    def delete_account(self):
        print("\n--- Delete Account ---")
        user = self.login()
        if user:
            Bank.data.remove(user)
            Bank.save()
            print("✅ Account deleted")


# -------- MAIN PROGRAM --------

bank = Bank()

while True:
    print("\n====== BANK MENU ======")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. View Details")
    print("5. Update Details")
    print("6. Delete Account")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        bank.create_account()
    elif choice == "2":
        bank.deposit()
    elif choice == "3":
        bank.withdraw()
    elif choice == "4":
        bank.details()
    elif choice == "5":
        bank.update_details()
    elif choice == "6":
        bank.delete_account()
    elif choice == "7":
        print("👋 Thank you for using the system!")
        break
    else:
        print("❌ Invalid choice")