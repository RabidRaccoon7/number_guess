import random

print("Rock, Paper, Scissors")

def game():
    items = ['ROCK','PAPER','SCISSORS']
    comp = random.choice(items)
    choice = input("Choose Rock, Paper, or Scissors? ")
    player = choice.upper()

    Wins = 0
    Loses = 0
    Draws = 0

    play_again = True

    def retry():
        try_again = input("Try Again? ").upper()
        if try_again == 'YES':
            play_again == True
            game()
            
        else:
            play_again == False
            

    while play_again == True:

        if player == comp:
            print('Draw')
            Draws = Draws + 1
            retry()

        elif player == 'ROCK' and comp == 'SCISSORS':
            print("You Win!!")
            Wins = Wins + 1
            retry()

        elif player == "PAPER" and comp == 'ROCK':
            print("You Win!!")
            Wins = Wins + 1
            retry()

        elif player == 'SCISSORS' and comp == 'PAPER':
            print("You Win!!")
            Wins = Wins + 1
            retry()

        else:
            print("You Lose.")
            Loses = Loses + 1
            retry()

        
        print(f"Wins:{Wins} Loses:{Loses} Draws:{Draws}")
        break
    

game()
