import re

expenses = []

CATEGORY_KEYWORDS = {
    "Food": ["lunch", "dinner", "breakfast", "coffee", "tea", "pizza", "burger", "biryani", "snack", "food", "zomato", "swiggy"],
    "Travel": ["metro", "auto", "cab", "uber", "ola", "bus", "train", "fuel", "petrol", "ticket", "flight"],
    "Study": ["book", "course", "pen", "notebook", "print", "exam", "fee", "udemy", "stationery"],
    "Entertainment": ["movie", "netflix", "spotify", "game", "concert", "outing"]
}

def auto_categorize(text):
    lower_text = text.lower()
    for category, keywords in CATEGORY_KEYWORDS.items():
        if any(word in lower_text for word in keywords):
            return category
    return "Other"

def add_expense_ai():
    prompt = input("Describe your expense naturally (e.g., 'Spent 250 on biryani lunch'): ").strip()
    amount_match = re.search(r"(\d+(?:\.\d+)?)", prompt)
    if not amount_match:
        print("Could not detect an amount. Please include a number (e.g., 150).\n")
        return

    amount = float(amount_match.group(1))
    if amount <= 0:
        print("Amount must be greater than 0.\n")
        return

    cleaned_title = re.sub(r"\b(spent|paid|rs|inr|rupees|for|on|at)\b|\d+(?:\.\d+)?", "", prompt, flags=re.IGNORECASE)
    title = " ".join(cleaned_title.split()).title() or "General Expense"
    category = auto_categorize(prompt)

    expenses.append({"title": title, "category": category, "amount": amount})
    print(f"AI Parsed -> Title: '{title}' | Category: {category} | Amount: ₹{amount:.2f}\n")

def view_expenses():
    if not expenses:
        print("No expenses recorded yet.\n")
        return
    print("\n--- Expense History ---")
    for idx, item in enumerate(expenses, start=1):
        print(f"{idx}. {item['title']} [{item['category']}] - ₹{item['amount']:.2f}")
    print()

def ai_spending_advisor():
    if not expenses:
        print("Add some expenses first to generate AI budget insights.\n")
        return

    total = sum(item["amount"] for item in expenses)
    category_totals = {}
    for item in expenses:
        category_totals[item["category"]] = category_totals.get(item["category"], 0) + item["amount"]

    top_category = max(category_totals, key=category_totals.get)
    top_share = (category_totals[top_category] / total) * 100

    print("\n--- AI Budget Advisor ---")
    print(f"Total Spent: ₹{total:.2f}")
    for cat, amt in category_totals.items():
        print(f"- {cat}: ₹{amt:.2f} ({(amt / total) * 100:.1f}%)")

    print(f"\nInsight: Your highest spending category is '{top_category}' at {top_share:.1f}% of your budget.")
    if top_share > 50:
        print(f"Recommendation: Consider setting a weekly cap on {top_category} to balance your expenses.\n")
    else:
        print("Recommendation: Your spending is well-distributed across categories.\n")

def main():
    while True:
        print("1. Add Expense (Natural Language AI Parser)")
        print("2. View All Expenses")
        print("3. AI Spending Insights & Advisor")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_expense_ai()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            ai_spending_advisor()
        elif choice == "4":
            print("Exiting Smart Expense Tracker.")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()
