import random

def game():
    num = random.randint(1,50)

    choice = int(input("Choose a number between 1 and 50. "))

    tries = 0


    while choice != num:
        print("Wrong! Try Again")
        tries = tries + 1
        if num < choice:
            choice = int(input(f"Choose a number lower than {choice}. "))
        else:
            choice = int(input(f"Choose a number higher than {choice}. "))

    print(f"It took you {tries + 1} tries to guess the number.")


game()

retry = input("Would you like to play again? Yes or No? ").upper()
if retry == "YES":
    game()
else:
    print("Thank you for playing!")