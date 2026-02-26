import random
print("enter your move from rock,paper ,scissors:")
moves=["r","p","s"]
while True:
    user=input("enter your move:")
    if user=="q":
        print("thanks for playing!")
        break

    computer=random.choice(moves)
    
    print(f"computer move:{computer}")
    if user not in moves and user!="q":
        print("invalid move")
    elif user=="s" and computer=="r" or user=="p" and computer=="s" or user=="r" and computer =="p":
        print("you lose!")
    elif user=="s" and computer=="p" or user=="p" and computer=="r" or user=="r" and computer=="s":
        print("you win!")
    elif user==computer:
        print("its a tie!")
    