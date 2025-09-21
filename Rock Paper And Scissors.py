import random
while True:
    user_action = input("Enter A Choice. Rock Paper or Scissors ")
    possible_action = ["rock","paper","scissors"]
    computer_action = random.choice(possible_action)
    print(f"You Choose {user_action},Computer Chose {computer_action}")
    if user_action == computer_action:
        print("Both Players Selected", user_action,"It's a Tie")
    elif user_action == "rock":
        if computer_action == "scissors":
            print("Rock Smashes Scissors. You Win")
        else:
            print("Paper Covers Rock. You Lose")
    elif user_action == "paper":
        if computer_action == "rock":
            print("Paper Covers Rock. You Win")
        else:
            print("Scissors Cuts Paper. You Lose")
    elif user_action == "scissors":
        if computer_action == "paper":
            print("Scissors Cuts Paper. You Win")
        else:
            print("rock Smashes Scissors. You Lose")