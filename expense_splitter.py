people = []
count = 0
while True:
    name = input("Enter your name: ")
    if name == "done":
        break
    spent = float(input(f"How much did {name} pay? "))
    people.append((name, spent))
    count += 1
print(count)
for person in people:
    print(f"{person[0]} paid ${person[1]:.2f}")
