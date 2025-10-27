from finance_manager import FinanceManager

def main():
    manager = FinanceManager()
    
    while True:
        print("\n===== 💸 Personal Financial Assistant =====")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View All Transactions")
        print("4. View Financial Summary")
        print("5. View Expense Chart")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            amount = float(input("Enter income amount: ₹"))
            category = input("Enter income category (e.g., Salary, Gift): ")
            note = input("Enter a note (optional): ")
            manager.add_transaction("Income", amount, category, note)
        
        elif choice == "2":
            amount = float(input("Enter expense amount: ₹"))
            category = input("Enter expense category (e.g., Food, Rent): ")
            note = input("Enter a note (optional): ")
            manager.add_transaction("Expense", amount, category, note)
        
        elif choice == "3":
            manager.view_transactions()
        
        elif choice == "4":
            manager.show_summary()
        
        elif choice == "5":
            manager.show_expense_chart()
        
        elif choice == "6":
            print("👋 Exiting Financial Assistant. Have a great day!")
            break
        
        else:
            print("❌ Invalid choice! Please enter between 1–6.")

if __name__ == "__main__":
    main()
