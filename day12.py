import random

def attempt(n):
    u_attempt = input(f"You have {n} attempts remaining to guess the number.\nMake a guess: ")
    return int(u_attempt)

def play(amount_of_rounds):
    number = random.randint(1, 100)
    user_attempt = 0
    for n in range(amount_of_rounds, 0, -1):
        user_attempt = attempt(n)
        if user_attempt == number:
            print(f"You got it! The answer was {number}.")
            break
        if n > 1:
            if user_attempt > number:
                print("Too high.")
            else:
                print("Too low.")
            print("Guess again.")

    if user_attempt != number:
        print(f"You've run out of guesses. The number was {number}. Refresh the page to run again.")

start = input("Welcome to the Number Guessing Game!\nI'm thinking of a number between 1 and 100.\n"
      "Choose a difficulty. Type 'easy' or 'hard': ")
if start == 'easy':
    play(10)
else:
    play(5)