def collect_payments(currency: str = "€") -> dict[str, float]:
    """Ask for names and amounts until 'done', and return each person's total paid."""
    paid = {}
    while True:
        name = input("Enter your name: ")
        if name.lower() == "done":
            break
        spent = float(input(f"How much did {name} pay? "))
        paid[name] = paid.get(name, 0) + spent
    return paid


def calculate_share(paid: dict[str, float], currency: str = "€") -> float:
    """Calculates share of each person in the group"""
    total = 0
    for name in paid:
        total += paid[name]
    share = total / len(paid)
    print(f"Total spent: {currency}{total:.2f}")
    return share


def print_balances(paid: dict[str, float], share: float, currency: str = "€") -> None:
    """Calculates balance and says what each person's status is regarding the trip expenses"""
    for name in paid:
        balance = paid[name] - share
        if abs(balance) < 0.005:
            print(f"{name} is settled up")
        elif balance > 0:
            print(f"{name} gets back {currency}{balance:.2f}")
        else:
            print(f"{name} owes {currency}{abs(balance):.2f}")


currency = "€"
paid = collect_payments()
share = calculate_share(paid, currency)
print(f"Each person's share is {currency}{share:.2f}")
print_balances(paid, share, currency=currency)
