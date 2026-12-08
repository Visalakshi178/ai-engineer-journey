import random

secret = random.randint(1, 20)

count = 0
guess = 0


while guess != secret and count < 5:
    guess = int(input("Enter a number: "))
    count += 1
    if guess < secret:
        print("Too Low")
    elif guess > secret:
        print("Too High")
    else:
        print(f"You got it in {count} tries!")

if guess != secret:
    print(f"The secret number was {secret}.")


people = []

while True:
    name = input("Enter your name: ")
    if name == "done":
        break
    spent = float(input(f"How much did {name} pay? "))
    people.append((name, spent))

total = 0
for person in people:
    total += person[1]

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
