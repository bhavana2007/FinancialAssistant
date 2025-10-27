import csv
from datetime import datetime
import matplotlib.pyplot as plt

class FinanceManager:
    def __init__(self, filename="data.csv"):
        self.filename = filename

    def add_transaction(self, t_type, amount, category, note=""):
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.filename, mode="a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([date, t_type, amount, category, note])
        print("✅ Transaction added successfully!")

    def view_transactions(self):
        try:
            with open(self.filename, mode="r") as file:
                reader = csv.reader(file)
                print("\n📊 All Transactions:")
                print("-" * 60)
                for row in reader:
                    print(f"Date: {row[0]} | Type: {row[1]} | Amount: ₹{row[2]} | Category: {row[3]} | Note: {row[4]}")
        except FileNotFoundError:
            print("❌ No transactions found! Please add some first.")

    def show_summary(self):
        income, expense = 0, 0
        try:
            with open(self.filename, mode="r") as file:
                reader = csv.reader(file)
                for row in reader:
                    if row[1].lower() == "income":
                        income += float(row[2])
                    elif row[1].lower() == "expense":
                        expense += float(row[2])
            balance = income - expense
            print("\n💰 Financial Summary:")
            print(f"Total Income : ₹{income}")
            print(f"Total Expense: ₹{expense}")
            print(f"Current Balance: ₹{balance}")
        except FileNotFoundError:
            print("❌ No transactions to summarize.")

    def show_expense_chart(self):
        try:
            categories = {}
            with open(self.filename, mode="r") as file:
                reader = csv.reader(file)
                for row in reader:
                    if row[1].lower() == "expense":
                        category = row[3]
                        amount = float(row[2])
                        categories[category] = categories.get(category, 0) + amount

            if not categories:
                print("❌ No expense data found to display chart.")
                return

            # Pie chart
            plt.figure(figsize=(7,7))
            plt.pie(categories.values(), labels=categories.keys(), autopct="%1.1f%%", startangle=90)
            plt.title("Expense Distribution by Category")
            plt.axis('equal')  # equal aspect ratio ensures pie is drawn as a circle
            plt.show()

        except FileNotFoundError:
            print("❌ No transaction data found! Please add expenses first.")
