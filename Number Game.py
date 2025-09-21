import random
number = random.randint(0,9)
print("I Will Generate A Number from 0 to 9 And You Have To guess the number")
print("The Game Ends When You Get the Correct Answer")
while True:
    guess = int(input("Give Me Your best Answer "))
    if number == guess:
        print("You Win the Game")
        print("The Number is " , number)
        break
    else:
        print("Your guess is Not Right. Try Again")