# snake water gun game

import random
def cheak (user,comp):
    if user==comp:
        return 0
    elif (user==0 and comp==2) or (user==1 and comp==0) or (user==2 and comp==1):
        return -1
    else:
        return 1

comp=random.randint(0,2)
user=int(input("enter 0 for snake, 1 for water, 2 for gun:"))

score=cheak(user,comp)
print("you:",user)
print("computer:",comp)

if score==0:
    print("tie")
elif score==-1:
    print("you lose")
else:
    print("you win")

