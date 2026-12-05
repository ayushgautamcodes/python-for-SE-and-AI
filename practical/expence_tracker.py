import json
from datetime import datetime
FILENAME = "expense.json"

def load_data():
    try:
        with open(FILENAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"expense": []}
    except json.JSONDecodeError:
        print(f"Error: {FILENAME} is corrupted and cannot be read.")
        return None

def save_data(data):
    with open(FILENAME, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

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

print("=========EXPENSE TRACKER=========")

while True:
    print("1-> Add expense in the list","\n2-> calculate all expenses","\n3-> view all expenses")
    choice = input("choose from the given option(1,2,3): ")
    if choice == "1":
        data = load_data()
        if data is not None:
            new_expense = get_expense_input()
            new_expense["id"] = len(data["expense"])+1
            data["expense"].append(new_expense)
            save_data(data)
            print("Expence saved!")
    elif choice == "2":
        data = load_data()
        total = sum(item["amount"] for item in data["expense"])
        print(f"Total expenses so far: {total:.2f}")

    elif choice == "3":
            data = load_data()
            if data is not None:
                if not data["expense"]:
                    print("No expenses recorded yet.")
                else:
                    print("\n--- All Expenses ---")
                    for item in data["expense"]:
                        print(
                            f"#{item['id']} | {item['date']} | {item['category']} | "
                            f"{item['amount']:.2f} | {item['paymentMethod']}"
                        )

    elif choice == "4":
            print("Goodbye!")
            break

    else:
            print("Invalid choice! Choose from 1, 2, 3, or 4.")
            

