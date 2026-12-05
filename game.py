import random
#Generate a random number.
while True:
    difficulty = input("select Difficulty (1-4):")
    if difficulty == "1":
      maxnumber = 10
      level = "easy"
      break
    elif difficulty == "2":
     maxnumber = 20
     level = "regular"
     break
    elif difficulty == "3":
     maxnumber = 50
     level = "professional"
     break
    elif difficulty == "4":
     maxnumber = 100
     level = "super star"
     break
    else:
        print("invalid difficulty")


secret_number = random.randint(1, maxnumber)
attempts = 0
max_attempts = 3

print("welcome to the number guessing game")
print(f"I have a number between 1 and {maxnumber}")

while attempts < max_attempts:
    try:
     guess = int(input("enter your guess: "))
    except ValueError:
        print("please enter a number")
        continue
    attempts += 1
    if guess < secret_number:
        print("your guess is too low, try again!!!!!!!!!!!")
    elif guess > secret_number:
        print("your guess is too high, try again!!!!!!!!!!!")
    else :
        print(f"Hooray, you won in {attempts} attempts")
else:
    print("max tril exceeded")

"""
1. limit the attempts of the player to just 3
2. prevent invalid  input
3. Add difficulty level. i.e easy = 1-10. regular = 1-20, professional = 1-50, super star = 1-100

"""




























































"""
1. Initialize a git repository for this using git init
2. Create an online repository for this project
3. push the files in this project to the online repository
"""


