import random
print("Welcome to the Guess the Number Game!")
computer=random.randint(1,20)
while True:
    num=int(input("enter your guess between 1,20:"))
    if num==computer:
        print("you got it right")
        break
    else:
        print("you loser")