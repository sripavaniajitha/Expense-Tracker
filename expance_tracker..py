import csv
from datetime import datetime
from collections import defaultdict

# Store all expenses
expenses = []

# Function to add an expense
def add_expense():

    while True:
        date = input("Enter date (YYYY-MM-DD): ")

        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date! Please enter YYYY-MM-DD.")

    category = input("Enter expense category: ").strip()

    if not category:
        print("Category cannot be empty!")
        return

    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be greater than zero!")
            else:
                break

        except ValueError:
            print("Please enter a valid number!")

    # Store expense as a dictionary
    expense = {
        "date": date,
        "category": category,
        "amount": amount
    }

    expenses.append(expense)

    print("Expense added successfully!")


# Function to display expenses
def view_expenses():

    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\n--- ALL EXPENSES ---")

    for expense in expenses:
        print(expense)


# Function to calculate category totals
def category_totals():

    totals = defaultdict(float)

    for expense in expenses:
        totals[expense["category"]] += expense["amount"]

    print("\n--- CATEGORY TOTALS ---")

    for category, total in totals.items():
        print(f"{category}: Rs. {total:.2f}")


# Function to save expenses to CSV
def save_to_csv():

    with open("expenses.csv", "w", newline="") as file:

        fieldnames = ["date", "category", "amount"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(expenses)

    print("Expenses saved to expenses.csv successfully!")


# Main program
while True:

    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Category-wise Total")
    print("4. Save to CSV")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        category_totals()

    elif choice == "4":
        save_to_csv()

    elif choice == "5":
        save_to_csv()
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")