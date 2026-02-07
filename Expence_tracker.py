expensesList = [ ] #list of expences in the form of dictionary

print("Welcome to Expense Tracker : “What gets tracked gets managed.” ")

while True:
    print("====MENU====")
    print("1. Add Expense")
    print("2. View All Expense")
    print("3. View total Kharcha")
    print("4. Exit")

    choice = int(input("Please Enter Your Choice : "))

    if (choice == 1):
        date = input ("Enter The date : ")
        category = input ("Please Enter Category(Food, Fashion, Travel, personal_Belonging) : ")
        description = input ("Enter the Description about your Expense : ")
        amount = float(input ("Enter the Amount : "))

        expense = {
            "date" : date,
            "category" : category,
            "description" : description,
            "amount" : amount
        }

        expensesList.append(expense)
        print("\n Done sir/Madam, Expense is Added successfully")

# 2. View all Expense

    elif (choice == 2):
        if (len (expensesList)==0):
            print("No Expense Added, Please proceed to record your expenses first. ")
        else: 
            print("====Expense List====")
            count = 1
            for eachkharcha in expensesList:
                print(f"Expense NO. {count} -> {eachkharcha["date"]}, {eachkharcha["category"]}, {eachkharcha["description"]}, {eachkharcha["amount"]}")
                count = count+1

# 3. View total spending

    elif (choice == 3):
        total = 0 
        for eachkharcha in expensesList:
            total = total + eachkharcha["amount"]

        print("\n total Expense = ", total)


# 4. Exit

    elif (choice == 4):
        print("DHANYAWAD, For Using Expense Tracker.")
        break

    else: 
        print("INVALID CHOICE, TRY AGAIN")
