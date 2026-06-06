import json
import random
from pathlib import Path
import tkinter as tk
from tkinter import messagebox


class Bank:
    database = 'data.json'
    data = []

    # Load data
    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.load(fs)
        else:
            data = []
    except:
        data = []

    @staticmethod
    def update():
        with open(Bank.database, 'w') as fs:
            json.dump(Bank.data, fs, indent=4)

    @staticmethod
    def find(acc, pin):
        for user in Bank.data:
            if user['accountNo'] == acc and user['pin'] == pin:
                return user
        return None


# ---------------- GUI ---------------- #

class BankApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Bank System")
        self.root.geometry("400x400")

        self.main_menu()

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    # -------- MENU -------- #
    def main_menu(self):
        self.clear()

        tk.Label(self.root, text="BANK SYSTEM", font=("Arial", 18)).pack(pady=20)

        tk.Button(self.root, text="Create Account", width=20, command=self.create_account).pack(pady=5)
        tk.Button(self.root, text="Deposit", width=20, command=self.deposit).pack(pady=5)
        tk.Button(self.root, text="Withdraw", width=20, command=self.withdraw).pack(pady=5)
        tk.Button(self.root, text="View Details", width=20, command=self.details).pack(pady=5)
        tk.Button(self.root, text="Delete Account", width=20, command=self.delete).pack(pady=5)

    # -------- CREATE ACCOUNT -------- #
    def create_account(self):
        self.clear()

        tk.Label(self.root, text="Create Account").pack()

        name = tk.Entry(self.root)
        age = tk.Entry(self.root)
        email = tk.Entry(self.root)
        pin = tk.Entry(self.root, show="*")

        for label, entry in [("Name", name), ("Age", age), ("Email", email), ("PIN", pin)]:
            tk.Label(self.root, text=label).pack()
            entry.pack()

        def submit():
            try:
                info = {
                    "name": name.get(),
                    "age": int(age.get()),
                    "email": email.get(),
                    "pin": pin.get(),
                    "accountNo": random.randint(100000000000, 999999999999),
                    "balance": 0
                }

                if info['age'] < 18 or len(info['pin']) != 4:
                    messagebox.showerror("Error", "Invalid age or PIN")
                    return

                Bank.data.append(info)
                Bank.update()

                messagebox.showinfo("Success", f"Account Created!\nAcc No: {info['accountNo']}")
                self.main_menu()

            except:
                messagebox.showerror("Error", "Invalid input")

        tk.Button(self.root, text="Submit", command=submit).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack()

    # -------- COMMON LOGIN -------- #
    def login(self, action):
        self.clear()

        tk.Label(self.root, text="Login").pack()

        acc = tk.Entry(self.root)
        pin = tk.Entry(self.root, show="*")

        tk.Label(self.root, text="Account No").pack()
        acc.pack()
        tk.Label(self.root, text="PIN").pack()
        pin.pack()

        def submit():
            try:
                user = Bank.find(int(acc.get()), pin.get())
                if user:
                    action(user)
                else:
                    messagebox.showerror("Error", "Invalid credentials")
            except:
                messagebox.showerror("Error", "Invalid input")

        tk.Button(self.root, text="Login", command=submit).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu).pack()

    # -------- DEPOSIT -------- #
    def deposit(self):
        def action(user):
            self.clear()

            amt = tk.Entry(self.root)
            tk.Label(self.root, text="Enter amount").pack()
            amt.pack()

            def submit():
                user['balance'] += float(amt.get())
                Bank.update()
                messagebox.showinfo("Success", f"Balance: {user['balance']}")
                self.main_menu()

            tk.Button(self.root, text="Deposit", command=submit).pack()

        self.login(action)

    # -------- WITHDRAW -------- #
    def withdraw(self):
        def action(user):
            self.clear()

            amt = tk.Entry(self.root)
            tk.Label(self.root, text="Enter amount").pack()
            amt.pack()

            def submit():
                amount = float(amt.get())
                if amount > user['balance']:
                    messagebox.showerror("Error", "Insufficient balance")
                else:
                    user['balance'] -= amount
                    Bank.update()
                    messagebox.showinfo("Success", f"Balance: {user['balance']}")
                    self.main_menu()

            tk.Button(self.root, text="Withdraw", command=submit).pack()

        self.login(action)

    # -------- DETAILS -------- #
    def details(self):
        def action(user):
            self.clear()

            for k, v in user.items():
                if k != "pin":
                    tk.Label(self.root, text=f"{k}: {v}").pack()

            tk.Button(self.root, text="Back", command=self.main_menu).pack()

        self.login(action)

    # -------- DELETE -------- #
    def delete(self):
        def action(user):
            Bank.data.remove(user)
            Bank.update()
            messagebox.showinfo("Deleted", "Account removed")
            self.main_menu()

        self.login(action)


# Run App
root = tk.Tk()
app = BankApp(root)
root.mainloop()