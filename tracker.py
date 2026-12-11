
# Expense Tracker - Installment 7: Remembers and Never Crashes
# Author: Kenneth V. Bermundo
# Description: Adds file handling and input validation.


def print_banner():
    """Display the program banner."""
    print("=" * 40)
    print("\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)


def print_menu():
    """Display the main menu."""
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Display the goodbye message and footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Kenneth V. Bermundo  |  Installment 7")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax amount."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the appropriate expense size message."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def ask_number(prompt):
    """Ask until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Please enter a number, e.g. 4.50")


def load_expenses():
    """Load saved expense records from the CSV file."""
    expenses = []

    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                line = line.strip()

                if line == "":
                    continue

                item, amount, category = line.split(",")

                expense = {
                    "item": item,
                    "amount": float(amount),
                    "category": category
                }

                expenses.append(expense)

        print(f"Loaded {len(expenses)} saved expenses.")

    except FileNotFoundError:
        print("No saved expenses yet.")

    return expenses


def save_expenses(expenses):
    """Save all expense records to the CSV file."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            item = expense["item"]
            amount = expense["amount"]
            category = expense["category"]

            file.write(f"{item},{amount},{category}\n")


def add_expense(expenses):
    """Add and save a new expense record."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    print(size_message(amount))

    save_expenses(expenses)


def show_expenses(expenses):
    """Display all recorded expenses."""
    if len(expenses) == 0:
        print("No expenses yet.")
    else:
        count = 0

        for expense in expenses:
            count += 1
            item = expense["item"]
            amount = expense["amount"]
            category = expense["category"]

            print(f"{count}. {item} ({category}):\t${amount:.2f}")


def show_total(expenses, tax_percent, budget):
    """Display expense totals and the budget verdict."""
    subtotal = 0
    count = len(expenses)

    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    over_budget = total > budget
    left = budget - total

    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"  Grand total:\t${total:.2f}")

    if over_budget:
        print(f"Over budget by ${total - budget:.2f}!")
    elif total > budget * 0.90:
        print(f"Careful: only ${left:.2f} left.")
    else:
        print(f"Within budget. ${left:.2f} left.")


def main():
    """Run the expense tracker program."""
    print_banner()

    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")

    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
            break
        else:
            print("Please choose 1, 2, 3 or 4.")


main()
