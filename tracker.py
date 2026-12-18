# Expense Tracker - Installment 7
# Author: Mark Franzen Tang

def print_banner():
    print("=" * 40)
    print("          EXPENSE TRACKER")
    print("=" * 40)

def print_menu():
    print("\nMAIN MENU")
    print(" [1] Add an expense")
    print(" [2] View all expenses")
    print(" [3] Show total spent")
    print(" [4] Exit")

def print_footer(name):
    print("-" * 40)
    print("Made by: Mark Franzen Tang | Installment 7")
    print("=" * 40)

def calculate_tax(subtotal, tax_percent):
    return subtotal * (tax_percent / 100)

def size_message(amount):
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."

def ask_number(prompt):
    while True:
        try:
            number = float(input(prompt).strip())

            if number < 0:
                print("  Please enter a number, e.g., 4.50")
            else:
                return number

        except ValueError:
            print("  Please enter a number, e.g., 4.50")

def load_expenses():
    expenses = []

    try:
        file = open("expenses.csv", "r")

        for line in file:
            line = line.strip()

            if line == "":
                continue

            parts = line.split(",")

            if len(parts) != 3:
                continue

            item = parts[0].strip()
            category = parts[2].strip().lower()

            try:
                amount = float(parts[1].strip())

                if item != "" and category != "" and amount >= 0:
                    expense = {
                        "item": item,
                        "amount": amount,
                        "category": category
                    }

                    expenses.append(expense)

            except ValueError:
                continue

        file.close()

    except FileNotFoundError:
        pass

    return expenses

def save_expenses(expenses):
    file = open("expenses.csv", "w")

    for expense in expenses:
        item = expense["item"].replace(",", " ")
        category = expense["category"].replace(",", " ")

        file.write(
            f"{item},{expense['amount']},{category}\n"
        )

    file.close()

def add_expense(expenses):
    item = input("Item? ").strip()

    while item == "":
        print("Item cannot be blank.")
        item = input("Item? ").strip()

    amount = ask_number("Amount? ")

    category = input("Category? ").strip().lower()

    while category == "":
        print("Category cannot be blank.")
        category = input("Category? ").strip().lower()

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    print(size_message(amount))

def show_expenses(expenses):
    if len(expenses) == 0:
        print("No saved expenses yet.")

    else:
        for number, expense in enumerate(expenses, start=1):
            print(
                f" {number}. {expense['item']} "
                f"({expense['category']}):\t"
                f"${expense['amount']:.2f}"
            )

def show_total(expenses, tax_percent, budget):
    subtotal = 0
    count = len(expenses)

    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    grand_total = subtotal + tax

    print(f"Expenses:\t{count}")
    print(f"Subtotal:\t${subtotal:.2f}")
    print(f"Tax ({tax_percent:.1f}%):\t${tax:.2f}")
    print(f"Grand Total:\t${grand_total:.2f}")

    if grand_total > budget:
        print(f"Over budget by ${grand_total - budget:.2f}!")

    elif grand_total > budget * 0.90:
        print(f"Careful: only ${budget - grand_total:.2f} left.")

    else:
        print(f"Within budget. ${budget - grand_total:.2f}")

def main():
    print_banner()

    expenses = load_expenses()

    if len(expenses) > 0:
        print(f"Loaded {len(expenses)} saved expenses.")
    else:
        print("No saved expenses yet.")

    name = input("What's your name? ").strip()

    while name == "":
        print("Name cannot be blank.")
        name = input("What's your name? ").strip()

    tax_percent = ask_number("Tax rate? % ")
    budget = ask_number("Your budget? ")

    print(f"Welcome, {name}!")

    choice = ""

    while choice != "4":
        print_menu()

        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)
            save_expenses(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses, tax_percent, budget)

        elif choice == "4":
            print(f"Goodbye, {name}!")

        else:
            print("Please choose 1, 2, 3 or 4.")

    print_footer(name)

main()
