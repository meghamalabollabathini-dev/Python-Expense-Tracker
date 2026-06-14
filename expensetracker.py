expenses = []

while True:
    print("\n===== EXPENSE TRACKER MENU =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Expenses")
    print("4. Search Expense")
    print("5. Edit Expense")
    print("6. Delete Expense")
    print("7. Count Expenses")
    print("8. Clear All Expenses")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter expense amount: "))
        category = input("Enter category: ")

        expense = {
            "amount": amount,
            "category": category
        }

        expenses.append(expense)
        print("Expense added successfully!")

    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses found.")
        else:
            print("\n===== EXPENSE LIST =====")

            for i in range(len(expenses)):
                print(
                    f"{i+1}. Amount: ₹{expenses[i]['amount']} | "
                    f"Category: {expenses[i]['category']}"
                )

    elif choice == "3":
        total = 0

        for expense in expenses:
            total = total + expense["amount"]

        print("Total Expenses: ₹", total)

    elif choice == "4":
        search = input("Enter category to search: ")

        found = False

        for expense in expenses:
            if expense["category"].lower() == search.lower():
                print(
                    f"Amount: ₹{expense['amount']} | "
                    f"Category: {expense['category']}"
                )
                found = True

        if not found:
            print("No matching expense found.")

    elif choice == "5":
        if len(expenses) == 0:
            print("No expenses available to edit.")

        else:
            print("\n===== EXPENSE LIST =====")

            for i in range(len(expenses)):
                print(
                    f"{i+1}. Amount: ₹{expenses[i]['amount']} | "
                    f"Category: {expenses[i]['category']}"
                )

            edit_num = int(input("Enter expense number to edit: "))

            if 1 <= edit_num <= len(expenses):

                new_amount = float(input("Enter new amount: "))
                new_category = input("Enter new category: ")

                expenses[edit_num - 1]["amount"] = new_amount
                expenses[edit_num - 1]["category"] = new_category

                print("Expense updated successfully!")

            else:
                print("Invalid expense number.")

    elif choice == "6":
        if len(expenses) == 0:
            print("No expenses available to delete.")

        else:
            print("\n===== EXPENSE LIST =====")

            for i in range(len(expenses)):
                print(
                    f"{i+1}. Amount: ₹{expenses[i]['amount']} | "
                    f"Category: {expenses[i]['category']}"
                )

            delete_num = int(input("Enter expense number to delete: "))

            if 1 <= delete_num <= len(expenses):

                removed = expenses.pop(delete_num - 1)

                print(
                    f"Deleted Expense: ₹{removed['amount']} "
                    f"({removed['category']})"
                )

            else:
                print("Invalid expense number.")

    elif choice == "7":
        print("Total Number of Expenses:", len(expenses))

    elif choice == "8":
        confirm = input(
            "Are you sure you want to clear all expenses? (yes/no): "
        )

        if confirm.lower() == "yes":
            expenses.clear()
            print("All expenses cleared successfully!")

        else:
            print("Operation cancelled.")

    elif choice == "9":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice. Please try again.")