import random
import Art
words= ['rock', 'paper', 'scissors' ]
print("Type 'Rock' 'Paper' 'Scissors' for user input")



end_of_game = True
while end_of_game is True:
    user=input("Your Choose option is ").lower()
    print(Art.art[user])

    computer=random.choice(words)
    print("Computer choose", Art.art[computer])
    
    print(f"Computer Value {computer}")
    if user == computer:
        print("Draw")
    elif user == "rock" and computer == "paper":
        print("Computer win") 
    elif user == "scissors" and computer == "paper":
        print("user win") 
    elif user == "paper" and computer == "rock":
        print("Computer win") 
    elif user == "paper" and computer == "scissors":
        print("computer win") 
    elif user == "scissors" and computer == "rock":
        print("computer win") 
    elif user == "rock" and computer == "scissors":
        print("user win") 
    else:
        print("You have a wrong input")
    x = input(print("DO you wanto play more? Press Y or N ")).lower()
    if x == "y":
        end_of_game= True
    else:
        end_of_game= False
        print(Art.end)
    #return 0