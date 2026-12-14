# Laboratory 6 - Installment 7: remembers and never crashes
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


def print_footer():
    """Display the program footer."""
    print("-" * 40)
    print("Made by: Ma. Cristina Batac  |  Installment 7")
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


def ask_number(prompt):
    """Ask until the user enters a valid number."""
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Load saved expenses from the CSV file."""
    expenses = []

    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                if line.strip() == "":
                    continue

                parts = line.strip().split(",")

                if len(parts) == 3:
                    expense = {
                        "item": parts[0],
                        "amount": float(parts[1]),
                        "category": parts[2]
                    }
                    expenses.append(expense)

        print(f"Loaded {len(expenses)} saved expenses.")

    except FileNotFoundError:
        print("No saved expenses yet.")

    return expenses


def save_expenses(expenses):
    """Save all expenses to the CSV file."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(
                f"{expense['item']},"
                f"{expense['amount']},"
                f"{expense['category']}\n"
            )


def add_expense(expenses):
    """Add a new expense and save the list."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower().replace(",", "")

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    save_expenses(expenses)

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
                f"({expense['category']}):\t"
                f"${expense['amount']:.2f}"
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
    print(f"  Subtotal:\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"  Grand total:\t${total:.2f}")

    if total > budget:
        print(f"  Over budget by ${total - budget:.2f}!")
    elif total > budget * 0.9:
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")


def main():
    """Run the expense tracker program."""
    print_banner()

    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")

    print(f"Welcome, {name}!")

    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ").strip()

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

    print_footer()


main()