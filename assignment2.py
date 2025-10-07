
#print (******************Simple expenses Tracker*****************************)
expenses = []

while True:
    name = input("Enter expense name (or 'done' to finish): ")
    if name.lower() == 'done':
        break
    amount = float(input(f"Enter amount for {name}: "))
    expenses.append({'name': name, 'amount': amount})

#Total Expenses
total = sum(item['amount'] for item in expenses)
print(f"\nTotal Expenses: ₦{total:.2f}")

#Highest Expense
highest = max(expenses, key=lambda x: x['amount'])
print(f"Highest Expense: {highest['name']} - ₦{highest['amount']}")

#Breakdown
print("\nExpense Breakdown:")
for item in expenses:
    print(f"{item['name']}: ₦{item['amount']}")