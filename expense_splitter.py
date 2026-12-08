# only one person at a time

people = []

while True:
    name = input("Enter your name: ")
    if name == "done":
        break
    spent = float(input(f"How much did {name} pay? "))
    people.append((spent, name))

total = 0
for i in people:
    total += i[0]

print(f"Total spent: ${total:.2f}")
share = total / len(people)

print(f"Each person's share: ${share:.2f}")

for name, paid in people:
    balance = paid - share

    if balance > 0:
        print(f"{name} gets back ${abs(balance):.2f} ")
    elif balance == 0:
        print(f"{name} is settled up")
    else:
        print(f"{name} owes ${abs(balance):.2f} ")


# can insert multiple names

paid = {}

while True:
    name = input("Enter your name: ")
    if name.lower() == "done":
        break
    spent = float(input(f"How much did {name} pay? "))
    if name in paid:
        paid[name] += spent
    else:
        paid[name] = spent

total = sum(paid.values())

share = total / len(paid)

print(f"The total of the trip is ${total}")

print(f"Each person's share: ${share:.2f}")

for name in paid:
    balance = paid[name] - share
    if abs(balance) < 0.005:
        print(f"{name} is settled up")
    elif balance > 0:
        print(f"{name} gets back ${balance:.2f}")
    else:
        print(f"{name} owes ${abs(balance):.2f}")
