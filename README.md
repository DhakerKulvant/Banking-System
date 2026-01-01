## 📌 Project Description
The **Online Banking System** is a desktop-based application developed using **Python (Tkinter GUI)** and **SQLite database**.  
It simulates basic banking operations such as user registration, login, account creation, deposit, withdrawal, fund transfer, balance checking, and transaction history.  

This project is ideal for learners interested in **Python GUI development**, **database management**, and **banking workflows**.

---

## 🖼️ Application Screenshot
![Online Banking Home Screen](onlineBank.jpg)

---

## 🚀 Features
- User Registration & Login Authentication  
- Create New Bank Account  
- Deposit Money  
- Withdraw Money  
- Transfer Money Between Accounts  
- Check Account Balance  
- View Transaction History  
- Input Validation (Email, Phone Number, DOB)  
- SQLite Database Integration  
- User-friendly Tkinter GUI  

---

## 🛠️ Technologies Used
- **Programming Language:** Python  
- **GUI Framework:** Tkinter  
- **Database:** SQLite3  
- **Additional Libraries:**
  - `tkcalendar`
  - `datetime`
  - `random`
  - `re` (Regular Expressions)

---

## 📂 Project Structure
```text
Online-Banking-System/
│
├── main.py              # Main application file
├── bank.db              # SQLite database
├── onlineBank.jpg       # Application screenshot
├── README.md            # Project documentation
└── requirements.txt     # Required Python libraries
```


---

## ⚙️ Installation \& Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/online-banking-system.git
cd online-banking-system
```


### 2️⃣ Install Required Libraries

```bash
pip install tkcalendar
```

> Tkinter usually comes pre-installed with Python.

### 3️⃣ Run the Application

```bash
python main.py
```


---

## 🧑‍💻 How It Works

1. **Register User** – Create login credentials.
2. **Login** – Authenticate using email \& password.
3. **Create Account** – Generate a unique bank account number.
4. **Deposit / Withdraw** – Update balance securely.
5. **Transfer Money** – Send money between accounts.
6. **Transaction History** – View recent transactions.
7. **Logout** – End session safely.

---

## 🗄️ Database Tables Used

- `Login`
- `create_account`
- `deposit`
- `withdraw`
- `Transfer`
- `Historyy`

---

## 🔐 Validation \& Security

- Email format validation
- Indian phone number validation
- Date of birth validation
- Prevents insufficient balance withdrawal
- Prevents same-account transfer

> ⚠️ **Note:** This is an educational project, not production-ready banking software.

---

## 🎯 Learning Outcomes

- Build desktop GUI applications using **Tkinter**
- Perform CRUD operations using **SQLite**
- Implement **form validation** using Regex
- Write modular, function-based Python code
- Handle errors and provide user-friendly feedback

---

## 👤 Author

**Kulvant Dhaker**
📍 India
🔗 [LinkedIn](https://linkedin.com/in/dhakerkulvant01)

```