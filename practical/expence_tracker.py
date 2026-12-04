import json
from datetime import datetime

filename = "expense.json"

print("=========EXPENSE TRACKER=========")


def get_expense_input():
    while True:
        category = input("Enter the category of your expense(eg:Food, Travel): ")
        if not category:
            print("category cannot be empty")
        else:
            break
    while True:
        try:
            amount = float(input("enter the amount: "))
            if amount <=0:
                print("amount can not be in negative!")
                continue
            break
        except ValueError:
            print("enter the valid amount in numbers(eg:100,250,1000): ")
    while True:
        date = input("Enter the date(YYYY-MM-DD): ")
        if not date:
            date = datetime.today().strftime("%Y-%m-%d")
            break
        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date! use YYYY-MM-DD format")
    allowed_method = ["Cash","UPI","Credit Card","Debit Card"]
    while True:
        print(f"Allowed methods{', '.join(allowed_method)}")
        method = input("Enter the payment method: ").strip()
        matched = None
        for m in allowed_method:
            if m.lower()==method.lower():
                matched = m
                break
        if matched is not None:
            pay_method = matched
            break
        else:
            print("Choose from the given methods!")
    return {
        "amount": amount,
        "category": category,
        "date": date,
        "paymentMethod": pay_method
    }

try:
    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)
except FileNotFoundError:
    print(f"{filename} is not found, Starting with default data")
    data = {"expense": []}
except json.JSONDecodeError:
    print(f"{filename} is corrupted and can not be read")
    data = None

if data is not None:
    new_expense = get_expense_input()
    new_expense["id"] = len(data["expense"]) + 1  # Auto-generate an ID

    data["expense"].append(new_expense)

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
    print("Expense saved successfully!")

    total = 0
    for item in data["expense"]:
        total += item["amount"]
    print(f"Total expenses so far: {total:.2f}")