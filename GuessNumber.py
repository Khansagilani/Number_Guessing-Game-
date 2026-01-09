import random
print("--------Welcome to Number Guessing Game--------")
choice = input(
    "--------Enter S to start playing or E to Exit--------:  ").upper()
Guess = False
num = random.randint(1, 100)
if (choice == 'S'):
    while (Guess == False):
        mynum = int(input(
            "--------Enter any number to Guess the number--------"))
        if (mynum == num):
            print()
            print(f"******You guessed it right, the Number was {mynum}******")
            Guess = True
        elif ((num - mynum) > 0 and (num - mynum < 10)):
            print(f"Your Guess {mynum} is low,Almost there! ")
        elif (num - mynum > 10):
            print(f"Your Guess {mynum} is too low ")
        elif (num - mynum < 0):
            print(f"Your Guess {mynum} is high ")

    print()
    print("-------- QUITTING... --------")
elif (choice == 'E'):
    print("-------- QUITTING... --------")
