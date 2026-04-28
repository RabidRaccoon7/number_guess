import random

secret_num = int(input("Guess a number between 1 and 5000000? "))

min_num = 0
max_num = 5000000

guess = 0
guesses = 0

while guess != secret_num:
    guess = random.randint(min_num,max_num)
    guesses = guesses + 1

    if guess > secret_num:
        max_num = guess
    else:
        min_num = guess

    print("Guessing...",guess)

print(f"The secret number was {secret_num}. It took me {guesses} guesses to get it correct.")