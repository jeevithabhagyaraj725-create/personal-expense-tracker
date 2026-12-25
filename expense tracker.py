import csv
from datetime import datetime

FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]


# Create CSV file if it does not exist
def create_file():
    try:
        with open(FILE, "r", newline="", encoding="utf-8") as f:
            pass
    except FileNotFoundError:
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


# Load expenses
def load_expenses():
    create_file()
    with open(FILE, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# Save expense
def save_expense(row):
    create_file()
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(row)


# Add expense
def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date!")
        return

    category = input("Enter category: ").strip()
    description = input("Enter description: ").strip()

    if not category or not description:
        print("Category and description cannot be empty!")
        return

    try:
        amount = float(input("Enter amount: "))
        if amount < 0:
            print("Amount cannot be negative!")
            return
    except ValueError:
        print("Enter a valid amount!")
        return

    row = {
        "date": date,
        "category": category,
        "description": description,
        "amount": str(amount)
    }

    save_expense(row)
    print("Expense added successfully!")


# View all expenses
def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found!")
        return

    print("\nDATE         CATEGORY     DESCRIPTION       AMOUNT")
    print("-" * 60)

    for e in expenses:
        print(f"{e['date']:<12} {e['category']:<12} "
              f"{e['description']:<18} {e['amount']}")


# Filter expenses
def filter_expenses():
    expenses = load_expenses()

    print("1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter choice: ")

    if choice == "1":
        category = input("Enter category: ").strip().lower()
        results = [
            e for e in expenses
            if e["category"].lower() == category
        ]

    elif choice == "2":
        month = input("Enter month (YYYY-MM): ")

        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("Invalid month!")
            return

        results = [
            e for e in expenses
            if e["date"][:7] == month
        ]

    else:
        print("Invalid choice!")
        return

    if results:
        for e in results:
            print(e)
    else:
        print("No matching expenses found!")


# Expense summary
def expense_summary():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found!")
        return

    totals = {}

    for e in expenses:
        category = e["category"]
        amount = float(e["amount"])

        totals[category] = totals.get(category, 0) + amount

    print("\nCategory Summary")

    for category, total in totals.items():
        print(category, ":", total)

    grand_total = sum(totals.values())

    biggest = max(expenses, key=lambda e: float(e["amount"]))

    print("\nGrand Total:", grand_total)
    print("Biggest Expense:", biggest)


# Main menu
def main():
    create_file()

    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            expense_summary()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Try again.")


main()