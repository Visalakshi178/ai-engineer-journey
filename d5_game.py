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
