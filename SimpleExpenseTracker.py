
expenses = {
    "Food": [],
    "Utilities": [],
    "Entertainment": [],
    "Transportation": [],
    "Healthcare": []
}


# Function to add expenses
def add_expense():
    category = input("Enter category: ").title()

    if category in expenses:
        try:
            amount = float(input("Enter expense amount: "))

            if amount <= 0:
                print("Amount must be greater than zero")
            else:
                expenses[category].append(amount)
                print("Expense added successfully")

        except ValueError:
            print("Please enter a valid number")

    else:
        print("Invalid category")


# Function to calculate total for one category
def category_total():
    category = input("Enter category: ").title()

    if category in expenses:
        total = sum(expenses[category])
        print(f"Total expense for {category}: ${total:.2f}")
    else:
        print("Invalid category")


# Function to calculate total and average
def calculate_average():

    for category in expenses:
        total = sum(expenses[category])

        if len(expenses[category]) > 0:
            average = total / len(expenses[category])
        else:
            average = 0

        print(f"{category}: Total = ${total:.2f}, Average = ${average:.2f}")


# Main program
while True:

    print("\n----- Expense Tracker -----")
    print("1. Add Expense")
    print("2. Category Total")
    print("3. Total and Average of All Categories")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        category_total()

    elif choice == "3":
        calculate_average()

    elif choice == "4":
        print("Thank you for using Expense Tracker")
        break

    else:
        print("Invalid choice. Please try again.")
