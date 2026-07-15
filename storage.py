# The first goal of version3 is data saving
'''Version-3: save all expenes to a text file'''
def save(expenses):
    # if the file does'nt exsists, Python creates it.
    # if the file already exists, Its old data is erased.
    with open("expenses.txt","w") as file:
        for expense in expenses: # loop through every expense in expenses list.
            # Write one expense to the text file
            # format: name,amount
            # example: milk,200
            file.write(f"{expense['name']},{expense['amount']}\n") # \n creates new line after each iteration
def load():
    try:
        expenses = [] # Create a eampty list to load loaded expenses.
        with open("expenses.txt","r") as file: # open the file in read mode.
            for line in file: # Read the file one line at a time
                name, amount = line.strip().split(",") # Remove the new line character and split at a comma(,).
                expense = {"name": name, "amount" : int(amount)} # Create a dictionary for one expense.
                expenses.append(expense) # Add dictionary(expense) to expenses list.
            return expenses # return complete list after reading all lines.
    except FileNotFoundError:
        return []
    