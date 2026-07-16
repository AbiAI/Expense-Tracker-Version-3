# version-3: main.py
# import the file
import expense as e
import storage as s
expenses = s.load()    # read expense.txt and put its data in expenses.
while True:
    print("__"*20)
    print("Main Menu--V3")
    print("="*20)
    print("1, Add Expense.")
    print("2, Remove Expense.")
    print("3, Show Expense.")
    print("4, Total Expense.")
    print("5, Edit Expense.")
    print("6, Search Expense.")
    print("7, Exit")
    choice = input("Choose number between( 1 to 7): ").strip()
    if choice == "1":
        e.add(expenses)
        s.save(expenses)
    elif choice == "2":
        e.remove(expenses)
        s.save(expenses)
    elif choice == "3":
        e.show(expenses)
    elif choice == "4":
        e.total(expenses)
    elif choice == "5":
        e.edit(expenses)
        s.save(expenses)
    elif choice == "6":
        e.search(expenses)
    elif choice == "7":
        print("Thanks for using this App")
        break
    else:
        print("Enter number between 1 to 7")
