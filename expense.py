# Expense Tracker Version 3
# file (expense.py)
def add(expenses):
    try:
        name = input("Enter Expense to Add: ").strip()
        amount = int(input("Enter Amount: "))
        expense = {"name":name, "amount":amount}
        expenses.append(expense)
        print("Expense added successfully.")
    except ValueError:
        print("Enter correct Amount.")
# Expense Tracker Version 3
# file (expense.py)
def remove(expenses):
    if not expenses:
        print("No expense to remove.")
        return
    found = False
    show(expenses)
    try:
        ItemIndexToDelete= int(input("Enter Expense number you want to remove: "))
        if len(expenses) < ItemIndexToDelete or ItemIndexToDelete<= 0:
            print("Enter expense number according given data: ")
            return
        for i, expense in enumerate(expenses):
            if i+1 == ItemIndexToDelete:
                expenses.pop(i)
                print("Expense remove successfully.")
                found = True
                break
        if not found:
            print("Expense not found.")
    except ValueError:
        print("Enter Valid expense number.")
def show(expenses):
    if not expenses:
        print("No Expenses Available.")
        return
    print("No | Name | Amount")
    for i, expense in enumerate(expenses):
        print(f"{i+1}. {expense['name']} | {expense['amount']}")
def total(expenses):
    if not expenses:
        print("No Expenses Available.")
        return
    totalAmount = 0
    for expense in expenses:
        totalAmount += expense["amount"]
    print(f"Total Amount = {totalAmount}")
def search(expenses):
    if not expenses:
        print("Expense not found.")
        return
    found = False
    find = input("Search Expense you want to find: ").strip()
    for i, expense in enumerate(expenses):
        if find.lower() in expense["name"].lower():
            print(f"{i+1}, Name = {expense['name']} | Value = {expense['amount']}")
            found = True
    if not found:
        print("Expense not found.")
def edit(expenses):
    if not expenses:
        print("No Expenses Available.")
        return
    show(expenses)
    try:
        newItem = int(input("Which expense you want to edit: "))
        if len(expenses) < newItem or newItem < 1:
            print("Enter number accordig given expense numbers: ")
            return
        for i, expense in enumerate(expenses):
            if i+1 == newItem:
                try:
                    newName = input("Enter new Expense name: ").strip()
                    newAmt = int(input("Enter Amount: "))
                    expense["name"] = newName
                    expense["amount"] = newAmt
                    print("Expense updated successfully.")
                except ValueError:
                    print("Enter correct Amount.")
    except ValueError:
        print("Please Enter correct number.")

