# Expense tracker application
# Updated for Module 1 submission
def add_transaction(ledger, ttype, raw_amount, description):
    description = description.strip()
    if not description:
        raise ValueError("Description cannot be empty.")
    try:
        amount = float(raw_amount)
    except ValueError:
        raise ValueError("Amount must be a number.")
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    ledger.append({"type": ttype, "amount": amount, "desc": description})
    return ledger


def running_balance(ledger):
    income = sum(t["amount"] for t in ledger if t["type"] == "income")
    expense = sum(t["amount"] for t in ledger if t["type"] == "expense")
    return income - expense


def format_summary(ledger):
    for i, t in enumerate(ledger, start=1):
        sign = "+" if t["type"] == "income" else "-"
        print(f"{i:>3}  {t['type']:<8}  {sign}${t['amount']:>10,.2f}  {t['desc']}")
    print(f"\nRunning balance: ${running_balance(ledger):>10,.2f}")


def main():
    ledger = []

    while True:
        ttype = input("Type (income/expense or 'q' to quit): ").strip().lower()

        if ttype == "q":
            break

        if ttype not in {"income", "expense"}:
            print("Invalid type. Use 'income' or 'expense'.")
            continue

        raw_amount = input("Amount: ")
        description = input("Description: ")

        try:
            add_transaction(ledger, ttype, raw_amount, description)
        except ValueError as e:
            print(e)
            continue

        print("\nCurrent Ledger:")
        format_summary(ledger)
        print("\n" + "-" * 40)


if __name__ == "__main__":
    main()