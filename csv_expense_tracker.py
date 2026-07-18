import csv
import os
from datetime import datetime
DATA_FILE = "expenses.csv"
HEADERS = ["Amount", "Category", "Date"]
def initialize_storage():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(HEADERS)
def validate_amount(raw_amount):
    cleaned = raw_amount.strip()
    if not cleaned:
        raise ValueError("Amount cannot be empty.")
    val = float(cleaned)
    if val <= 0:
        raise ValueError("Amount must be strictly superior to 0.")
    return val
def validate_category(raw_category):
    cleaned = raw_category.strip()
    if not cleaned:
        raise ValueError("Category cannot be emtpy.")
    if cleaned.isdigit():
        raise ValueError("Category cannot be a pure number.")
    return cleaned.title()
def validate_date(raw_date):
    cleaned = raw_date.strip()
    if not cleaned:
        raise ValueError("Date cannot be empty.")
    parsed_date = datetime.strptime(cleaned, "%Y-%m-%d")
    return parsed_date.strftime("%Y-%m-%d")
def append_expense(amount, category, date):
    with open(DATA_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([amount, category, date])
def real_all_expenses():
    expenses = []
    if not os.path.exists(DATA_FILE):
        return expenses
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                expenses.append({
                    "Amount": float(row["Amount"]),
                    "Category": row["Category"],
                    "Date": row["Date"]
                })
            except (ValueError, KeyError):
                continue
    return expenses
def calculate_monthly_total(expenses, target_year_month):
    try:
        datetime.strptime(target_year_month, "%Y-%m")
    except ValueError:
        raise ValueError("Month filter must follow the exact YYYY-MM.")
    total = 0.0
    for item in expenses:
        if item["Date"].startswith(target_year_month):
            total += item["Amount"]
    return total
def run_app():
    initialize_storage()
    while True:
        print("\n=== Personal Expense Tracker CLI ===")
        print("1. Log New Expense")
        print("2. Display All Logged Expenses")
        print("3. Filter Expenses by Category")
        print("4. Compute Monthly Total Expenses")
        print("5. Exit Application")
        choice = input("Select an option (1-5): ").strip()
        if choice == "1":
            while True:
                try:
                    amt = validate_amount(input("Enter spending amount: "))
                    break
                except ValueError as e:
                    print(f"Input Error: {e}")
            while True:
                try:
                    cat = validate_category(input("Enter spending category: "))
                    break
                except ValueError as e:
                    print(f"Input Error: {e}")
            while True:
                try:
                    dt = validate_date(input("Enter date (YYYY-MM-DD) or blank for today: ") or datetime.today().strftime('%Y-%m-%d'))
                    break
                except ValueError as e:
                    print(f" Input Error: {e} Please use YYYY-MM-DD layout.")
                    
            append_expense(amt, cat, dt)
            print(f"✅ Expense logged successfully: ${amt:.2f} under '{cat}' on {dt}")
        elif choice == "2":
            records = real_all_expenses()
            if not records:
                print("No transactions tracked yet.")
                continue
            print(f"\n{'Amount':<12} | {'Category':<15} | {'Date':<12}")
            print("-" * 45)
            for r in records:
                print(f"${r['Amount']:<11.2f} | {r['Category']:<15} | {r['Date']:<12}")
        elif choice == "3":
            cat_query = input("Enter the category string to filter by: ").strip().title()
            records = real_all_expenses()
            filtered = [r for r in records if r["Category"] == cat_query]
            if not filtered:
                print(f"No recorded listings match the category: '{cat_query}'")
                continue
            print(f"\n--- Filtered Results for '{cat_query}' ---")
            for r in filtered:
                print(f"- ${r['Amount']:.2f} on {r['Date']}")
        elif choice == "4":
            while True:           
                month_input = input("Enter a target year and month (YYYY-MM): ").strip()
                try:
                    records = real_all_expenses()
                    m_total = calculate_monthly_total(records, month_input)
                    print(f"Total expenses computed for {month_input}: ${m_total:.2f}")
                    break
                except ValueError as e:
                    print(f"Input Error: {e}")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print(f"Invalid menu item sequence chosen. Select another option.")
if __name__ == "__main__":
    run_app()
                
                          
