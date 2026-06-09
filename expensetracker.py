expenses = []

while True:
    print("\nExpense Tracker")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total")
    print("4. Category Summary")
    print("5. Delete summary")
    print("6. Exit")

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

        print()

    elif choice == "5":
        if len(expenses) == 0:
            print("No expenses to delete!")
        else:
            print("\nExpenses:")
            for i, expense in enumerate(expenses, start=1):
                print(f"{i}. {expense['category']} - ₹{expense['amount']}")

            delete_num = int(input("\nEnter expense number to delete: "))
            if 1 <= delete_num <= len(expenses):
                removed = expenses.pop(delete_num - 1)
                print(f"Deleted: {removed['category']} - ₹{removed['amount']}")
            else:
                print("Invalid expense number!")
    elif choice == "6":
        print("Exiting Expense Tracker. Goodbye!")
        break
    else:
        print("Invalid choice")
