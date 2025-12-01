
import random

num = random.randint(1, 20)
attempts = 0

print("Guess a number between 1–20")

while True:
    guess = int(input("Your guess: "))
    attempts += 1

    if guess == num:
        print("Correct! Attempts:", attempts)
        break
    elif guess < num:
        print("Too Low!")
    else:
        print("Too High!")