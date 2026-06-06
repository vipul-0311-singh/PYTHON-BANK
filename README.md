# 🏦 Bank Management System

A simple command-line **Bank Management System** built with Python that allows users to create accounts, deposit and withdraw money, view account details, update information, and delete accounts. All account data is stored persistently using a JSON file.

## 📌 Features

- Create a new bank account
- Secure login using Account Number and PIN
- Deposit money
- Withdraw money
- View account details
- Update account information
- Delete account
- Persistent data storage using JSON

## 🛠️ Technologies Used

- Python 3
- JSON
- Random Module
- Pathlib Module

## 📂 Project Structure

```text
Bank-Management-System/
│
├── main.py          # Main application file
├── data.json        # Stores account data
└── README.md        # Project documentation
```

## 🚀 Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/bank-management-system.git
cd bank-management-system
```

### Run the Program

```bash
python main.py
```

## 📋 Menu Options

```text
====== BANK MENU ======

1. Create Account
2. Deposit Money
3. Withdraw Money
4. View Details
5. Update Details
6. Delete Account
7. Exit
```

## 🔐 Account Creation Rules

- User must be at least 18 years old.
- PIN must contain exactly 4 digits.
- A unique 12-digit account number is generated automatically.

## 💾 Data Storage

Account information is stored in `data.json`.

Example:

```json
[
    {
        "name": "John Doe",
        "age": 25,
        "email": "john@example.com",
        "pin": "1234",
        "accountNo": 123456789012,
        "balance": 5000
    }
]
```

## 📖 Functionalities

### Create Account
Creates a new account and generates a unique account number.

### Deposit Money
Adds funds to the account after successful authentication.

### Withdraw Money
Withdraws funds if sufficient balance is available.

### View Details
Displays account information except the PIN.

### Update Details
Allows users to update their name and email.

### Delete Account
Permanently removes an account from the system.

## ⚠️ Limitations

- PINs are stored in plain text.
- No email validation.
- No transaction history.
- Local JSON storage only.
- No fund transfer feature.

## 🔮 Future Enhancements

- PIN encryption
- Email validation
- Transaction history
- Fund transfer between accounts
- Database integration (MySQL/PostgreSQL)
- GUI with Tkinter
- Web application using Flask or Django

## 🤝 Contributing

Contributions are welcome. Feel free to fork the repository and submit a pull request.

## 📜 License

This project is licensed under the MIT License.

---

**Made with Python ❤️**
