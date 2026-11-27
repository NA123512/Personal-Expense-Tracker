"""
============================================================================
Project Title : Personal Expense Tracker (Python Version)
Course        : CSE 1st Semester (Structured Programming)
Concepts Used : Dictionaries/Classes, Lists, Loops, Functions, File I/O
============================================================================
"""

FILE_NAME = "expenses.txt"

def load_expenses():
    """Load expenses from expenses.txt on startup."""
    expenses = []
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                parts = line.strip().split(maxsplit=3)
                if len(parts) == 4:
                    date, category, amount, note = parts
                    expenses.append({
                        "date": date,
                        "category": category,
                        "amount": float(amount),
                        "note": note
                    })
    except FileNotFoundError:
        # File doesn't exist yet, start with empty list
        pass
    return expenses

def save_expenses(expenses):
    """Save all expenses to expenses.txt."""
    try:
        with open(FILE_NAME, "w") as file:
            for exp in expenses:
                file.write(f"{exp['date']} {exp['category']} {exp['amount']:.2f} {exp['note']}\n")
    except Exception as e:
        print(f"\n[Error] Could not save expenses: {e}")

def calculate_total(expenses):
    """Calculate grand total spending."""
    return sum(exp["amount"] for exp in expenses)

def check_budget_alert(total_spent, budget):
    """Check budget status and show warning (>80%) or danger (>100%) alert."""
    percentage = (total_spent / budget) * 100 if budget > 0 else 0.0

    print("\n---------------- BUDGET STATUS ----------------")
    print(f"Total Budget   : {budget:.2f}")
    print(f"Total Spent    : {total_spent:.2f}")
    print(f"Budget Used    : {percentage:.1f}%")

    if total_spent > budget:
        print(f"\n>>> [DANGER ALERT] Over budget by {total_spent - budget:.2f}! <<<")
        print("You have exceeded 100% of your budget. Stop extra spending!")
    elif percentage >= 80.0:
        print(f"\n>>> [WARNING ALERT] Approaching budget limit! <<<")
        print(f"You have consumed {percentage:.1f}% of your budget. Remaining: {budget - total_spent:.2f}")
    else:
        print(f"\n[STATUS: SAFE] You are well within your budget. Remaining: {budget - total_spent:.2f}")
    print("-----------------------------------------------")

def add_expense(expenses, budget):
    """Add a new expense record."""
    print("\n--- ADD NEW EXPENSE ---")
    date = input("Enter Date (DD-MM-YYYY): ").strip()

    print("\nSelect Category:")
    print("  1. Food")
    print("  2. Transport")
    print("  3. Study")
    print("  4. Others")

    category_map = {"1": "Food", "2": "Transport", "3": "Study", "4": "Others"}
    cat_choice = input("Enter category choice (1-4): ").strip()
    category = category_map.get(cat_choice, "Others")

    while True:
        try:
            amount = float(input("Enter Amount: "))
            if amount <= 0:
                print("Amount must be positive!")
                continue
            break
        except ValueError:
            print("Invalid input! Please enter a valid number.")

    note = input("Enter Short Note / Description: ").strip()

    expenses.append({
        "date": date,
        "category": category,
        "amount": amount,
        "note": note
    })

    save_expenses(expenses)
    print("\n[Success] Expense added and saved successfully!")

    total_spent = calculate_total(expenses)
    check_budget_alert(total_spent, budget)

def view_all_expenses(expenses):
    """Display all recorded expenses in a neat table."""
    if not expenses:
        print("\n[Info] No expenses recorded yet.")
        return

    print("\n============================= ALL EXPENSES =============================")
    print(f"{'No.':<4} | {'Date':<12} | {'Category':<12} | {'Amount':<10} | {'Note':<25}")
    print("-" * 72)

    total = 0.0
    for idx, exp in enumerate(expenses, 1):
        print(f"{idx:<4} | {exp['date']:<12} | {exp['category']:<12} | {exp['amount']:<10.2f} | {exp['note']:<25}")
        total += exp["amount"]

    print("-" * 72)
    print(f"Grand Total Spending: {total:.2f}")
    print("========================================================================")

def show_category_summary_and_highest(expenses):
    """Show category breakdown and single highest expense."""
    if not expenses:
        print("\n[Info] No expenses recorded yet.")
        return

    totals = {"Food": 0.0, "Transport": 0.0, "Study": 0.0, "Others": 0.0}
    highest_expense = expenses[0]

    for exp in expenses:
        cat = exp["category"]
        if cat in totals:
            totals[cat] += exp["amount"]
        else:
            totals["Others"] += exp["amount"]

        if exp["amount"] > highest_expense["amount"]:
            highest_expense = exp

    grand_total = sum(totals.values())

    print("\n================ CATEGORY-WISE SUMMARY ================")
    print(f"{'1. Food':<15} : {totals['Food']:.2f}")
    print(f"{'2. Transport':<15} : {totals['Transport']:.2f}")
    print(f"{'3. Study':<15} : {totals['Study']:.2f}")
    print(f"{'4. Others':<15} : {totals['Others']:.2f}")
    print("-" * 55)
    print(f"{'Grand Total':<15} : {grand_total:.2f}")
    print("=======================================================")

    print("\n=================== HIGHEST EXPENSE ===================")
    print(f"Date     : {highest_expense['date']}")
    print(f"Category : {highest_expense['category']}")
    print(f"Amount   : {highest_expense['amount']:.2f}")
    print(f"Note     : {highest_expense['note']}")
    print("=======================================================")

def main():
    print("============================================================")
    print("         WELCOME TO PERSONAL EXPENSE TRACKER                ")
    print("============================================================")

    expenses = load_expenses()
    if expenses:
        print(f"[Info] Successfully loaded {len(expenses)} existing expense(s) from '{FILE_NAME}'.")
    else:
        print("[Info] No previous records found. Starting fresh!")

    while True:
        try:
            budget = float(input("\nPlease set your total budget for this period: "))
            if budget <= 0:
                print("Budget must be a positive number.")
                continue
            break
        except ValueError:
            print("Please enter a valid numeric value.")

    check_budget_alert(calculate_total(expenses), budget)

    while True:
        print("\n==================== MAIN MENU ====================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Category-wise Summary & Highest Expense")
        print("4. Budget Alert Check")
        print("5. Exit")
        print("===================================================")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_expense(expenses, budget)
        elif choice == "2":
            view_all_expenses(expenses)
        elif choice == "3":
            show_category_summary_and_highest(expenses)
        elif choice == "4":
            check_budget_alert(calculate_total(expenses), budget)
        elif choice == "5":
            save_expenses(expenses)
            print(f"\nSaving your data to '{FILE_NAME}'...")
            print("All data saved successfully!")
            print("Thank you for using Personal Expense Tracker. Goodbye!")
            break
        else:
            print("\n[Error] Invalid option! Please choose between 1 and 5.")

if __name__ == "__main__":
    main()
