from w2d3_hints import collect_payments, calculate_share, print_balances

currency = "€"
paid = collect_payments()
share = calculate_share(paid, currency)
print(f"Each person's share is {currency}{share:.2f}")
print_balances(paid, share, currency=currency)
