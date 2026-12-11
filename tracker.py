
# Expense Tracker - Installment 6: Every Job a Function
# Author: Kenneth V. Bermundo
# Description: Organizes the tracker using functions and expense records.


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
    print("Made by: Kenneth V. Bermundo  |  Installment 6")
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


def add_expense(expenses):
    """Add a new expense record to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    print(size_message(amount))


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

            print(f"{count}. {item} ({category}):\t${amount}")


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
    print(f"  Subtotal:\t${subtotal}")
    print(f"  Tax ({tax_percent}%):\t${tax}")
    print(f"  Grand total:\t${total}")

    if over_budget:
        print(f"Over budget by ${total - budget}!")
    elif total > budget * 0.90:
        print(f"Careful: only ${left} left.")
    else:
        print(f"Within budget. ${left} left.")


def main():
    """Run the expense tracker program."""
    expenses = []

    print_banner()

    name = input("\nWhat's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))

    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ")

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
