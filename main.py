import json

try:
    with open("expense_data.json", "r") as input_file:
        data = json.load(input_file)
        expenses = data["expense_dict"]
        expense_id = data["last_used_id"]

except (FileNotFoundError, json.JSONDecodeError):
    expenses = {}
    expense_id = 0

stop_running = False
changed = False

def view_expense(expense_dict):
    while True:
        print("View Menu: 1: View all 2: By category, 3: By date, 4: Back")
        choice = input("Enter view method: ")
        if choice == "1":
            view_all(expense_dict)
        elif choice == "2":
            view_by_category(expense_dict)
        elif choice == "3":
            view_by_date(expense_dict)    
        elif choice == "4":
            break
        else:
            print("Invalid input, please enter a valid number associated with viewing method")

def add_expense(current_expense_id, expense_dict):
    entry_id = generate_id(current_expense_id)
    while True:
        try:
            amount = float(input("Amount: "))
            break
        except ValueError:
            print("Please enter a valid numerical amount")
    category = input("Category: ")
    date = input("Expenditure Date (YYYY-MM-DD): ")
    expense_dict[str(entry_id)] = {"amount": amount, "category": category, "date": date}
    print("Expense added successfully!")
    return entry_id

def edit_expense(edit_dict, new_data):
    edit_id = new_data["edit_id"]
    change = False
    if new_data["new_amount"]:
        edit_dict[edit_id]["amount"] = new_data["new_amount"]
        change = True
    if new_data["new_category"]:
        edit_dict[edit_id]["category"] = new_data["new_category"]
        change = True
    if new_data["new_date"]:
        edit_dict[edit_id]["date"] = new_data["new_date"]
        change = True
    return change

def delete_expense(delete_id, expense_dict):
    try:
        del expense_dict[delete_id]
        return True
    except KeyError:
        print("Deletion Failed: ID cannot be found")
        return False

def exit_program(last_used_id, expense_dict, is_changed):
    if is_changed:
        write_file(last_used_id, expense_dict)
    print("===Expense Tracker Closed===")
    return True

def edit_expense_interface(expense_dict):
    edit_id = get_id_input()
    try:
        data = expense_dict[edit_id]
        print("Enter to skip, Insert new value then Enter to edit")
        while True:
            try:
                new_amount = input(f"Amount[{data['amount']}]: ")
                if new_amount == "":
                  break
                else:
                    new_amount = float(new_amount)
                    break
            except ValueError:
                print("Invalid amount: Not a number")
        new_category = input(f"Category[{data['category']}]: ")
        new_date = input(f"Date[(YYYY-MM-DD){data['date']}]: ")
        return {"edit_id": edit_id, "new_amount": new_amount, "new_category": new_category, "new_date": new_date}
    except KeyError:
        print("ID not found")
        return

def view_all(expense_dict):
    if expense_dict:
        for key in expense_dict:
            print(f"{key}: {expense_dict[key]}")
    else:
        print("No expenses in record")

def view_by_category(expense_dict):
    given_category = input("Enter the category: ")
    shown  = False
    for key in expense_dict:
        if expense_dict[key]["category"] == given_category:
            print(f"{key}: {expense_dict[key]}")
            shown = True
    if not shown:
        print("No expenses of given category in record")

def view_by_date(expense_dict):
        given_date = input("Enter the date [YYYY-MM_DD]: ")
        shown  = False
        for key in expense_dict:
            if expense_dict[key]["date"] == given_date:
                print(f"{key}: {expense_dict[key]}")
                shown = True
        if not shown:
            print("No expenses of given date in record")

def get_id_input():
    while True:
        try:
            given_id = int(input("Enter ID: "))
            return str(given_id)
        except ValueError:
            print("Please enter a valid ID")

def take_input():
    while True:
        user_inp = input("Enter the associated number to perform a action: ")
        if user_inp in ["1", "2", "3", "4", "5"]:
            return user_inp
        else:
            print("please enter a valid number according to action")

def generate_id(current_id):
    new_id = current_id+1
    return new_id

def write_file(last_used_id, expense_dict):
    with open("expense_data.json", "w") as output_file:
        data = {"last_used_id": last_used_id, "expense_dict": expense_dict}
        json.dump(data, output_file)



def action_handler(user_inp):
    global expense_id, changed
    if user_inp == "1":
        view_expense(expenses)
    elif user_inp == "2":
        expense_id = add_expense(expense_id, expenses)
        changed = True
        
    elif user_inp == "3":
        data = edit_expense_interface(expenses)
        if data:
          changed = edit_expense(expenses, data)

    elif user_inp == "4":
        delete_id = get_id_input()
        changed = delete_expense(delete_id, expenses) or changed
    elif user_inp == "5":
        exit_program(expense_id, expenses, changed)
        return True
 

while not stop_running:
    print("===Expense Tracker Action Menu=== ")
    print("1: View Expenses, 2: Add Expense, 3: Edit Expense, 4: Delete Expense, 5: Exit")
    user_inp = take_input()
    running = action_handler(user_inp)
    stop_running = stop_running or running