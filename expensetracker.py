expenses = []

while True:
    print("\nExpense Tracker")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total")
    print("4. Category Summary")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        category = input("Enter category: ")
        amount = float(input("Enter amount: "))

        expenses.append({
            "category": category,
            "amount": amount
        })

        print("Expense added!")

    elif choice == "2":
        print("\nExpenses:")
        for expense in expenses:
            print(f"{expense['category']} - ₹{expense['amount']}")

    elif choice == "3":
        total = sum(expense["amount"] for expense in expenses)
        print(f"Total Spent: ₹{total}")

    elif choice == "4":
        summary = {}
        for expense in expenses:
            category = expense["category"]
            amount = expense["amount"]
            if category in summary:
                summary[category] += amount
            else:
                summary[category] = amount

        print("\nCategory Summary:")
        for category, total in summary.items():
            print(f"{category}: ₹{total}")

    elif choice == "5":
        print("Exiting...")
        break 

    else:
        print("Invalid choice")
