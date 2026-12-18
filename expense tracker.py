#Expense Tracker Project

expenseslist = [] #list of all expenses
print("Welcome to Expense Tracker: ")

while True:
  print("What you want to do: \n" 
        "1. Add Expense \n" 
        "2. View All Expenses \n"
        "3. View Total Expense \n" 
        "4. Exit\n")
  choice = int(input("Select anyone option: \n"))
#Add Expense
  # if(choice==1):
  match choice:
    case 1:
      date = input("Add your Date of Expense: \n")
      category = input("Add category of Expense: \n")
      description = input("Add Remark: \n")
      amount = float(input("Amount of Expense: \n"))

      expense = {
        "Date": date,
        "Category": category,
        "Description" : description,
        "Amount" : amount}
      expenseslist.append(expense)
      print("\nExpense added successfully!")
    case 2:
      if(len(expenseslist)==0):
        print("\nNo Expenses done yet!")
      else:
        print("\nList of total Expenses are: \n")
        count = 1
        for everyexpense in expenseslist:
          print(f"S.no.{count} -> {everyexpense["Date"]}, {everyexpense["Category"]}, {everyexpense["Description"]}, {everyexpense["Amount"]}")
          count = count+1
    case 3:
      total = 0
      for everyexpens in expenseslist:
        total = total + everyexpens["Amount"]
      print("\nTotal expense = ", total)
    case 4:
      print("Thanks! Visit Again")
      break
    case _:
      print("Invalid input!")
