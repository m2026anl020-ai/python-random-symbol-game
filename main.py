

import random
import msvcrt
Min_amt= 100
R=["A","B","C"]
S=["A","B","C"]
T=["A","B","C"]

x=int( input("Enter your amount"))
print ("your final amount is:- ",x)
        
def play(x):
    if not( x>= Min_amt):
        print("Insufficient Amount")
        return
    else:
        A=random.choice(R)
        B=random.choice(S)
        C=random.choice(T)
        if (A == B and B == C):
            print("Hurry! You Won")
        else:
            print("Oh! Sorry you lost this time")
def withdrawal():
    print(f"Your balace is  {x}")
    print("your amount is withdrawal")
def a():
    while input("Type one space, then press Enter: ") != " ":
        print("Please type one space.")
while True:

    a()        
    print("1. play")
    print("2. withdrawal")
    choice =input("Choice play or withdrawal: ").strip().lower()
    if choice in ("1", "play"):
        play(x)
    elif choice in ("2", "withdrawal"):
        withdrawal()
        break
    else:
        print("Please choice Play or Withdrawal")
        
