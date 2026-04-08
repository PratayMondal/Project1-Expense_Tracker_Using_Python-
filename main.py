# # Expense Tracker Project

# expensesList = [] #list of all expenses
# print(" Welcome to Expense Tracker : ")

# while True:
#     print("====MENU====📑")
#     print("1. Add Expense")
#     print("2. View All Expenses")
#     print("3. View Total Expenses")
#     print("4. Exit")

#     choice = int(input("Please Enter Your Choice : "))

# # 1. ADD EXPENSE
#     if(choice == 1):
#         date = input("In which date you made an expense?: ")
#         category = input("Enter Category? (Food, Travel, Makeup, Books): ")
#         description= input("Add more detail to it: ") 
#         amount = float(input("Enter the amount: "))

#         expense = {
#             "date": date,
#             "category": category,
#             "description": description,
#             "amount": amount
#         }

#         expensesList.append(expense)
#         print(" \nDONE. Expense is added successfully")

# # 2. VIEW ALL EXPENSES
#     elif(choice == 2):
#         if(len(expensesList) == 0):
#             print("No Expenses Added. First make some expenses")
#         else:
#             print("==== List of all expenses💸💲 ====")
#             count = 1
#             for eachitem in expensesList:
#                 print(f"Expense Number{count} -> {eachitem["date"]}, {eachitem["category"]}, {eachitem["description"]}, {eachitem["amount"]}")
#                 count = count + 1

# # 3. VIEW TOTAL SPENDING
#     elif(choice == 3):
#         total = 0
#         for eachitem in expensesList:
#             total = total + eachitem["amount"]

#         print("\n Total Expenses📲 = ", total)

# #  4. EXIT

#     elif(choice == 4):
#         print("Thank You for using our system 💻")
#         break
#     else:
#         print("Invalid Choice🚫. Try Again ")


# EXPENSE TRACKER

# You are required to build a simple personal finance management tool. 
# The program should allow the user to: 
# ●  Add an expense with details like date, category, description, and amount. 
 
# ●  View all recorded expenses in a clean format. 
 
# ●  Calculate total spending so far. 
 
# ●  Exit the program gracefully when the user chooses to. 
 
# All tasks must be implemented using loops, if-else, lists, and dictionaries 
# only. No user-defined functions or file handling should be used.

# Expense Tracker Project

expensesList = [] #List of all expenses

print(" Welcome to Expenses Tracker: ")

while True:
    print("====MENU====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Expenses")
    print("4. Exit")

    choice = int(input("Please Enter Your Choice : "))

# 1. ADD EXPENSE
    if(choice == 1):
        date = input("In which date you made an expense?: ")
        category = input("Enter Category? (Food, Travel, Makeup, Books): ")
        description = input("Enter more detail to it: ")
        amount = float(input("Enter the amount: "))

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expensesList.append(expense)
        print(" \nDONE BRO. Expense is added successfuly")

# 2. VIEW ALL EXPENSES

    elif(choice == 2):
        if(len(expensesList) == 0):
            print("No Expenses Added. First make some expenses")
        else:
            print("==== List of all Expenses ====")
            count = 1
            for eachitem in expensesList:
                print(f"Expense Number{count} -> {eachitem["date"]}, {eachitem["category"]}")
                count = count + 1

# 3. VIEW TOTAL SPENDING
    elif(choice == 3):
        total = 0
        for eachitem in expensesList:
            total = total + eachitem["amount"]
        
        print("\n Total Expenses = ", total)

# 4. EXIT
    elif(choice == 4):
        print("Thank you for using our system")
        break
    else:
        print("Invalid Choice. Try again")









       

    
