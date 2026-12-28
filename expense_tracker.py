import csv
import os
from datetime import datetime

# CSV file location
FILE_NAME = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "expenses.csv"
)

HEADERS = ["Name", "Amount", "Category", "Date"]


# 1. ADD EXPENSE
def add_expense():

    print("\n===== ADD NEW EXPENSE =====")

    name = input("Enter expense name: ")

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    category = input("Enter category: ")

    date = datetime.now().strftime("%Y-%m-%d")

    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists or os.path.getsize(FILE_NAME) == 0:
            writer.writerow(HEADERS)

        writer.writerow([name, amount, category, date])

    print("\nExpense added successfully!")
    print("Date:", date)


# 2. VIEW EXPENSES
def view_expenses():

    print("\n===== YOUR EXPENSES =====")

    if not os.path.exists(FILE_NAME):
        print("No expenses found!")
        return

    with open(FILE_NAME, "r") as file:

        reader = csv.DictReader(file)

        found = False

        for row in reader:

            found = True

            print("\nName:", row["Name"])
            print("Amount: Rs.", row["Amount"])
            print("Category:", row["Category"])
            print("Date:", row.get("Date") or "Not recorded")

            print("------------------------")

        if not found:
            print("No expenses found!")


# 3. CALCULATE TOTAL
def calculate_total():

    total = 0

    if not os.path.exists(FILE_NAME):
        print("No expenses found!")
        return

    with open(FILE_NAME, "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            if row["Amount"]:
                total += float(row["Amount"])

    print("\n===== TOTAL EXPENSES =====")
    print("Total Expenses: Rs.", total)


# 4. CATEGORY-WISE ANALYSIS
def category_analysis():

    categories = {}

    if not os.path.exists(FILE_NAME):
        print("No expenses found!")
        return

    with open(FILE_NAME, "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            category = row["Category"]
            amount = float(row["Amount"])

            categories[category] = (
                categories.get(category, 0) + amount
            )

    print("\n===== CATEGORY-WISE EXPENSES =====")

    for category, total in categories.items():

        print(category, ": Rs.", total)


# 5. MONTHLY EXPENSE SUMMARY
def monthly_summary():

    month = input("Enter month (YYYY-MM): ")

    try:
        datetime.strptime(month, "%Y-%m")

    except ValueError:
        print("Invalid month format! Use YYYY-MM.")
        return

    total = 0
    categories = {}

    if not os.path.exists(FILE_NAME):
        print("No expenses found!")
        return

    with open(FILE_NAME, "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            date = row.get("Date") or ""

            if date.startswith(month):

                category = row["Category"]
                amount = float(row["Amount"])

                total += amount

                categories[category] = (
                    categories.get(category, 0) + amount
                )

    print("\n===== MONTHLY EXPENSE SUMMARY =====")
    print("Month:", month)

    if total == 0:

        print("No expenses found for this month!")

    else:

        for category, amount in categories.items():

            print(category, ": Rs.", amount)

        print("------------------------")
        print("Total Monthly Expenses: Rs.", total)


# MAIN MENU
while True:

    print("\n===== PERSONAL EXPENSE TRACKER =====")

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total")
    print("4. Category-wise Analysis")
    print("5. Monthly Expense Summary")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        add_expense()

    elif choice == "2":

        view_expenses()

    elif choice == "3":

        calculate_total()

    elif choice == "4":

        category_analysis()

    elif choice == "5":

        monthly_summary()

    elif choice == "6":

        print("Thank you for using Expense Tracker!")
        break

    else:

        print("Invalid choice! Please try again.")