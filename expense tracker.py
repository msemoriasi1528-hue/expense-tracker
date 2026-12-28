import csv
import os
from datetime import date
from helpers import get_amount
from helpers import get_number
from helpers import get_date

def show_menu():
    print("""------------
1. Add an expense
2. Delete an expense
3. View all expenses
4. Show the total
5. Show totals by category
6. Show totals by month
7. Quit
""")

def choice():
    option = input("Pick an option: ")
    return option

def add_expense(filename):
    with open(filename, "a", newline="") as file:
        writer = csv.writer(file)
        day = get_date("Date (YYYY-MM-DD, or Enter for today): ")
        category = input("What category is this expense? ").strip().lower()
        description = input("What is the description for this expense? ")
        amount = get_amount("How much was the expense? ")
        writer.writerow([day, category, description, f"{amount:.2f}"])

def load_expenses(filename):
    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)
        expenses = []
        for row in reader:
            expenses.append(row)
        return expenses

def delete_expense(filename):
    expenses = load_expenses(filename)
    for number, row in enumerate(expenses, start=1):
        print(f"{number}.", row["Date"], row["Description"], f"${row["Amount"]}")
    choice = get_number("Which number would you like to delete? (Enter '-1' to cancel) ")
    while choice != -1:
        if choice in range(1, len(expenses)+1):
            expenses.pop(choice - 1)
            with open(filename, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Date", "Category", "Description", "Amount"])
                for row in expenses:
                    writer.writerow([row["Date"], row["Category"], row["Description"], row["Amount"]])
        else:
            print("Invalid option.")
        choice = get_number("Which number would you like to delete? (Enter to cancel.) ")

def show_expenses(filename):
    expenses = load_expenses(filename)
    if len(expenses) == 0:
        print("No expenses yet.")
    else:
        for row in expenses:
            print(row["Date"], row["Category"], row["Description"], f"${row["Amount"]}")

def show_total(filename):
    expenses = load_expenses(filename)
    total = 0
    for row in expenses:
        total += float(row["Amount"])
    print(f"Total: ${total:.2f}")

def show_categories(filename):
    expenses = load_expenses(filename)
    categories = {}
    for row in expenses:
        if row["Category"] in categories:
            categories[row["Category"]] += float(row["Amount"])
        else:
            categories[row["Category"]] = float(row["Amount"])
    for item, amount in categories.items():
        print(f"{item.title()} Total: ${amount:.2f}")

def show_month(filename):
    expenses = load_expenses(filename)
    total = 0
    month = get_number("Which month? ")
    year = get_number("Which year? ")
    for row in expenses:
        number = int(row["Date"][5:7])
        year_number = int(row["Date"][:4])
        if month == number and year == year_number:
            total += float(row["Amount"])
    if total == 0:
        print("No expenses for that month.")
    else:
        print(f"Total: ${total:.2f}")

    
FILENAME = "expenses.csv"
if not os.path.exists(FILENAME):
    with open(FILENAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Description", "Amount"])

show_menu()
option = choice()
while option != "7":
    if option == "1":
        add_expense(FILENAME)

    elif option == "2":
        delete_expense(FILENAME)

    elif option == "3":
        show_expenses(FILENAME)

    elif option == "4":
        show_total(FILENAME)

    elif option == "5":
        show_categories(FILENAME)

    elif option == "6":
        show_month(FILENAME)

    else:
        print("That is not a valid option.")
    print("")
    show_menu()
    option = choice()

print("Goodbye!")
