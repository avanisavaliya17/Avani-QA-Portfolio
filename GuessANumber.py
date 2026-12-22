import random

num=random.randint(1,20)

while True:

    guess=int(input("Guess A number between 1 to 20 :"))
    if guess==num:
        print("You Guessed A correct number")
        break
    elif guess>num:
        print("You Guessed A Greater number")
    elif guess<num:
        print("You Guessed A Smaller number")

