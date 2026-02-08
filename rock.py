import random
computer=random.choice(["rock","paper","scissors"])
user=input("enter your choice rock, paper or scissors:")
user=user.lower()
print("you choose:",user)
print("computer choose:",computer)
if computer==user:
    print("its a tie")
elif(computer=="rock" and user=="scissors") or (computer=="paper" and user=="rock") or (computer=="scissors" and user=="paper"):
    print("you lose")
else:
    print("you win")