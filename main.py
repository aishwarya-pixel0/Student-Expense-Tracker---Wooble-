def add_expenses(expenses):
    date = input("Enter the date in (YYYY-MM-DD) format : ")
    amount = int(input("Enter the amount : ₹"))
    if amount<=0:
        print("Please enter a valid amount, greater than 0.")
        return
    category = input("Enter the category : ")
    expenses.append({'date':date,'amount':amount,'category':category})
    print("Expense added successfully!")

def view_expenses(expenses):
    print("\nDate          Amount      Category")
    print("-" * 35)
    for e in expenses:
        print(f"{e['date']:<12}{e['amount']:>12}{e['category']:>8}")

def total_spent(expenses):
    total=0
    for e in expenses:
        total += e['amount']
    return total

def top_category(expenses):
    totals={}
    for e in expenses:
        category  = e['category']
        amount = e['amount']
        totals[category] = totals.get(category,0) + amount
    return max(totals,key=totals.get)

def budget_status(expenses,budget):
    total = total_spent(expenses)
    percentage = (total/budget)*100
    print("Budget : ₹",budget)
    print("Total Spent : ₹",total)
    remaining = budget-total
    if remaining>0:
        print("Remaining budget : ₹",remaining)
        #dividing by 30 because I have assumed for a month having 30 days
        print(f"Recommended daily spending: ₹{(remaining//30)}/day")
    if percentage<70:
        print("You are well within the budget!")
    elif 70<=percentage<90:
        print("SLOW DOWN :  You have used more than 70% of your budget")
    elif 90<=percentage<100:
        print("CAUTION : Budget almost EXHAUSTED!!")
    elif percentage==100:
        print("Budget reached")
    else:
        print(f"*** Budget has been exceeded by ₹{total-budget} ***")

def main():
    expenses = [{'date': '2026-06-21', 'amount': 80, 'category': 'food'},
                {'date': '2026-06-22', 'amount': 120, 'category': 'travel'},
                {'date': '2026-06-23', 'amount': 340, 'category': 'stationary'}]
    budget = int(input("Enter a monthly budget : "))
    while True:
        print("Student Expense Management System")
        print("\n1.Add Expense\n2.View Expenses\n3.Total Spent\n4.Top Category\n5.Budget Status\n6.Exit")
        choice = int(input("Enter choice : "))
        if choice==1:
            add_expenses(expenses)

        elif choice==2:
            view_expenses(expenses)
            budget_status(expenses, budget)
        elif choice==3:
            print("Total Spent : ₹",total_spent(expenses))
        elif choice==4:
            print("Top Category: ",top_category(expenses))
        elif choice==5:
            print("Thank you!")
            exit()
        else:
            print("Invalid choice. Please enter a valid choice.")
if __name__=="__main__":
    main()
