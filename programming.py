from datetime import datetime
import json

import matplotlib.pyplot as plt


class TrackerExpenses:
    def __init__(self):
        self.expenses = []
        self.goal = 0
        self.budget = 0
        self.recurring_expenses = []

    def add_expenses(self, amount, category, date=None):
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        self.expenses.append((float(amount), str(category).strip().lower(), date))

    def add_recurring_expenses(self, amount, category, frequency):
        self.recurring_expenses.append(
            {
                "amount": float(amount),
                "category": str(category).strip().lower(),
                "frequency": str(frequency).strip().lower(),
                "last_added": datetime.now(),
            }
        )

    def check_recurring(self):
        today = datetime.now()
        if not self.recurring_expenses:
            print("No recurring expenses yet.")
            return

        for expense in self.recurring_expenses:
            days_passed = (today - expense["last_added"]).days
            if expense["frequency"] == "daily" and days_passed >= 1:
                self.add_expenses(expense["amount"], expense["category"], today.strftime("%Y-%m-%d"))
                expense["last_added"] = today
            elif expense["frequency"] == "weekly" and days_passed >= 7:
                self.add_expenses(expense["amount"], expense["category"], today.strftime("%Y-%m-%d"))
                expense["last_added"] = today
            elif expense["frequency"] == "monthly" and days_passed >= 30:
                self.add_expenses(expense["amount"], expense["category"], today.strftime("%Y-%m-%d"))
                expense["last_added"] = today

    def view_expenses(self):
        if not self.expenses:
            print("\nNo expenses yet.")
            return []

        print("\n--- Your Expenses ---")
        for i, (amount, category, date) in enumerate(self.expenses, start=1):
            print(f"{i}. ${amount:.2f} | {category.title()} | {date}")
        return self.expenses

    def plot_category_pie(self):
        totals = self.category_total()
        if not totals:
            print("\nNo expenses to display in the graph.")
            return

        labels = [category.title() for category in totals.keys()]
        amounts = list(totals.values())
        plt.figure(figsize=(7, 7))
        plt.pie(amounts, labels=labels, autopct="%1.1f%%", startangle=140)
        plt.title("Expense Breakdown by Category")
        plt.tight_layout()
        plt.show()

    def plot_Expense_bar(self):
        if not self.expenses:
            print("\nNo expenses to display in the bar chart.")
            return

        amounts = [amount for amount, _, _ in self.expenses]
        labels = [f"{category.title()} ({date})" for _, category, date in self.expenses]
        plt.figure(figsize=(10, 5))
        plt.bar(labels, amounts, color="skyblue")
        plt.ylabel("Amount ($)")
        plt.title("Individual Expenses Amounts")
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        plt.show()

    def calculate_median(self):
        if not self.expenses:
            return 0.0

        amounts = sorted(amount for amount, _, _ in self.expenses)
        n = len(amounts)
        if n % 2 == 1:
            return amounts[n // 2]
        return (amounts[(n // 2) - 1] + amounts[n // 2]) / 2

    def calculate_total_and_average(self):
        if not self.expenses:
            return 0.0, 0.0

        total = sum(amount for amount, _, _ in self.expenses)
        average = total / len(self.expenses)
        return total, average

    def stats(self):
        if not self.expenses:
            print("\nNo expenses to calculate stats.")
            return

        total, average = self.calculate_total_and_average()
        median = self.calculate_median()
        print("\n--- Financial Summary ---")
        print(f"Total Spent: ${total:.2f}")
        print(f"Average Cost: ${average:.2f}")
        print(f"Median Cost: ${median:.2f}")

    def warning_budget(self, budget):
        if not self.expenses:
            print("\nNo expenses yet.")
            return

        total_spent = sum(amount for amount, _, _ in self.expenses)
        if total_spent > budget:
            print(f"⚠️ Warning: You overspent your budget by ${total_spent - budget:.2f}!")
        else:
            remaining = budget - total_spent
            print(f"✅ Within budget: ${remaining:.2f} remaining out of ${budget:.2f}")

    def category_total(self):
        totals = {}
        for amount, category, _ in self.expenses:
            totals[category] = totals.get(category, 0) + amount
        return totals

    def delete_index(self, index):
        if index < 0 or index >= len(self.expenses):
            print(f"Invalid index. Please enter a number between 0 and {len(self.expenses) - 1}.")
            return

        removed = self.expenses.pop(index)
        print(f"Successfully deleted expense: ${removed[0]:.2f} - {removed[1]}")

    def search_expenses(self, category):
        print(f"\n--- Search Results for '{category}' ---")
        found = False
        for amount, cat, date in self.expenses:
            if category.lower() in cat.lower():
                print(f"${amount:.2f} | {cat.title()} | {date}")
                found = True

        if not found:
            print("No matching expenses found.")

    def savings(self, goal):
        saved = sum(amount for amount, category, _ in self.expenses if category.lower() == "savings")
        if saved >= goal:
            print(f"🎉 Congrats! You reached your savings goal of ${goal:.2f} (Saved: ${saved:.2f})")
        else:
            remaining = goal - saved
            print(f"Almost there! Saved: ${saved:.2f} | Need: ${remaining:.2f} more to reach ${goal:.2f}")

    def top_3_expenses(self):
        if not self.expenses:
            return []
        return sorted(self.expenses, key=lambda x: x[0], reverse=True)[:3]

    def saved(self):
        data = {"expenses": [list(item) for item in self.expenses]}
        with open("expenses.json", "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
        print("Data saved successfully.")

    def load_file(self):
        try:
            with open("expenses.json", "r", encoding="utf-8") as file:
                data = json.load(file)
                self.expenses = [tuple(item) for item in data.get("expenses", [])]
            print("Expenses loaded successfully.")
        except FileNotFoundError:
            print("No previous expense data file found. Starting fresh.")


def menu():
    print("\n--- Expense Tracker Menu ---")
    print("1. Add Expense")
    print("2. Add Recurring Expense")
    print("3. Check Recurring Expenses")
    print("4. View All Expenses")
    print("5. View Summary & Top 3")
    print("6. Delete Expense")
    print("7. Search Expenses")
    print("8. Category Totals")
    print("9. Check Savings Goal")
    print("10. View Pie Chart")
    print("11. View Bar Chart")
    print("12. Save and Exit")



def main():
    tracker = TrackerExpenses()
    tracker.load_file()

    while True:
        menu()
        choice = input("Enter your option (1-12): ").strip()

        if choice == "1":
            try:
                amount = float(input("Enter amount: $"))
                category = input("Enter category: ").strip().lower()
                tracker.add_expenses(amount, category)
                print("Expense added successfully!")
            except ValueError:
                print("Invalid input! Please enter a valid number for amount.")

        elif choice == "2":
            try:
                amount = float(input("Enter amount: $"))
                category = input("Enter category: ").strip().lower()
                frequency = input("What is the frequency? (daily/weekly/monthly): ").strip().lower()
                tracker.add_recurring_expenses(amount, category, frequency)
                print("Recurring expense added successfully.")
            except ValueError:
                print("Wrong data. Please try again later.")

        elif choice == "3":
            tracker.check_recurring()

        elif choice == "4":
            tracker.view_expenses()
            input("\nPress Enter to return to the menu: ")

        elif choice == "5":
            tracker.stats()
            top_3 = tracker.top_3_expenses()
            if top_3:
                print("\n--- Top 3 Largest Expenses ---")
                for amount, cat, date in top_3:
                    print(f"${amount:.2f} | {cat.title()} | {date}")
            input("Press Enter to return to the menu: ")

        elif choice == "6":
            tracker.view_expenses()
            if tracker.expenses:
                try:
                    index = int(input("Enter index number to delete: ")) - 1
                    tracker.delete_index(index)
                except ValueError:
                    print("Please enter a valid integer index.")
            input("Press Enter to return to the menu: ")

        elif choice == "7":
            category = input("Enter category to search: ").strip()
            tracker.search_expenses(category)
            input("Press Enter to return to the menu: ")

        elif choice == "8":
            totals = tracker.category_total()
            if totals:
                print("\n--- Category Totals ---")
                for category, amount in totals.items():
                    print(f"{category.title()}: ${amount:.2f}")
                input("Press Enter to return to the menu: ")
            else:
                print("\nNo expenses found.")

        elif choice == "9":
            try:
                goal = float(input("Enter your savings goal: $"))
                tracker.savings(goal)
                input("Press Enter to return to the menu: ")
            except ValueError:
                print("Invalid goal input.")

        elif choice == "10":
            tracker.plot_category_pie()
            input("Press Enter to return to the menu: ")

        elif choice == "11":
            tracker.plot_Expense_bar()
            input("Press Enter to return to the menu: ")

        elif choice == "12":
            tracker.saved()
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please select 1 through 12.")


if __name__ == "__main__":
    main()
