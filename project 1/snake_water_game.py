import random
"""
1 for snake
-1 for water
0 for gun
"""

computer=random.choice([0,-1,1])
youstr=input("Enter your choice: ")
youDict = {"s": 1, "w": -1, "g": 0}
reversedict = {1: "Snake", -1: "Water", 0: "Gun"}

you = youDict[youstr]

print(f"you choose {reversedict[you]}\nand computer choosed {reversedict[computer]}")

if (computer==you):
    print("This match is Draw !!")
else:
    if(computer==-1 and you==0):
        print("You lose !!")
    elif (computer==-1 and you==1):
        print("you lose !!")
    elif(computer==1 and you==0):
        print("you win !!")
    elif(computer==1 and you==-1):
        print("you win !!")
    elif(computer==0 and you==-1):
        print("you win !!")
    elif (computer==-0 and you==1):
        print("you lose !!")
    else:
        print("Something went wrong XXX")
    