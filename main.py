import random

secret = random.randint(1, 100)
count = 0

while True:
    try:
        guess = int(input("Guess a number between 1 and 100: "))
    except ValueError:
        print("That's not a number, try again.")
        continue

    count += 1
    if guess == secret:
        print(f"You got it in {count} guesses!")
        break
    elif guess < secret:
        print("Too low!")
    else:
        print("Too high!")