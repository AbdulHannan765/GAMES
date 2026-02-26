import random
number=random.randint(1,100)
print("guess a number between 1 and 100")
while True:
    guess=int(input("enter the number:"))
    if guess==number:
        print("you have guessed the right number!")
        break
    elif guess<number:
        print("guess a higher number")
    else:
        print("gues a lower number")