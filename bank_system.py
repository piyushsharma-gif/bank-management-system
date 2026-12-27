"""Bank Account Management System (Python + SQLite)."""
import sqlite3

db = sqlite3.connect("bank.db")
db.execute("""CREATE TABLE IF NOT EXISTS accounts (
    acc_no INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    balance REAL NOT NULL DEFAULT 0)""")
db.execute("""CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    acc_no INTEGER NOT NULL,
    type TEXT NOT NULL,
    amount REAL NOT NULL,
    time TEXT DEFAULT CURRENT_TIMESTAMP)""")


def create_account(name):
    if not name.strip():
        raise ValueError("Name cannot be empty")
    with db:  # commits on success, rolls back on error
        cur = db.execute("INSERT INTO accounts (name) VALUES (?)", (name.strip(),))
    return cur.lastrowid


def get_balance(acc_no):
    row = db.execute("SELECT balance FROM accounts WHERE acc_no = ?", (acc_no,)).fetchone()
    if row is None:
        raise ValueError("Account not found")
    return row[0]


def change_balance(acc_no, amount, kind):
    if not 0 < amount < float("inf"):
        raise ValueError("Amount must be a positive number")
    balance = get_balance(acc_no)
    if kind == "withdraw" and amount > balance:
        raise ValueError("Insufficient balance")
    new_balance = balance + amount if kind == "deposit" else balance - amount
    with db:  # balance update and history are saved together
        db.execute("UPDATE accounts SET balance = ? WHERE acc_no = ?", (new_balance, acc_no))
        db.execute("INSERT INTO transactions (acc_no, type, amount) VALUES (?, ?, ?)",
                   (acc_no, kind, amount))
    return new_balance


def history(acc_no):
    return db.execute("SELECT type, amount, time FROM transactions WHERE acc_no = ? ORDER BY id",
                      (acc_no,)).fetchall()


def main():
    while True:
        choice = input("\n1.Create 2.Deposit 3.Withdraw 4.Balance 5.History 6.Exit: ")
        try:
            if choice == "1":
                print("Account number:", create_account(input("Name: ")))
            elif choice in ("2", "3"):
                acc = int(input("Account number: "))
                amt = float(input("Amount: "))
                kind = "deposit" if choice == "2" else "withdraw"
                print("New balance:", change_balance(acc, amt, kind))
            elif choice == "4":
                print("Balance:", get_balance(int(input("Account number: "))))
            elif choice == "5":
                for row in history(int(input("Account number: "))):
                    print(row)
            elif choice == "6":
                break
            else:
                print("Invalid choice")
        except ValueError as error:
            print("Error:", error)


if __name__ == "__main__":
    main()