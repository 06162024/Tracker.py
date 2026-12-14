# Laboratory 6 - Installment 6: every job a function
# Expense Tracker
# Made by: Ma. Cristina Batac

def print_banner():
    """Print the expense tracker banner."""
    print("=" * 40)
    print("            EXPENSE TRACKER")
    print("        Know where your money goes.")
    print("=" * 40)


def print_menu():
    """Display the main menu."""
    print()
    print("MAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Display the program footer."""
    print("-" * 40)
    print(f"Made by: {name}  |  Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Calculate the tax amount."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return a message based on the expense amount."""
    if amount > 200:
        return "  Huge expense - are you sure?"
    elif amount > 100:
        return "  Big expense."
    elif amount > 50:
        return "  Moderate expense."
    else:
        return "  Small expense."


def add_expense(expenses):
    """Add a new expense to the expense list."""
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
    print()

    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        number = 1

        for expense in expenses:
            print(
                f"  {number}. {expense['item']} "
                f"({expense['category']}): "
                f"${expense['amount']}"
            )
            number += 1


def show_total(expenses, tax_percent, budget):
    """Display the expense totals and budget status."""
    subtotal = 0.0
    count = len(expenses)

    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total

    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal}")
    print(f"  Tax ({tax_percent}%):\t${tax}")
    print(f"  Grand total:\t${total}")

    if total > budget:
        print(f"  Over budget by ${total - budget:.1f}!")
    elif total > budget * 0.9:
        print(f"  Careful: only ${left:.1f} left.")
    else:
        print(f"  Within budget. ${left:.1f} left.")


def main():
    """Run the expense tracker program."""
    print_banner()

    expenses = []

    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses, tax_percent, budget)

        elif choice == "4":
            print(f"Goodbye, {name}!")

        else:
            print("  Please choose 1, 2, 3 or 4.")

    print_footer(name)


main()
