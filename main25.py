# rock paper scissors game

import random
def check(user, comp):
    if user == comp:
        return 0
    elif (user == 0 and comp == 2) or (user == 1 and comp == 0) or (user == 2 and comp == 1):
        return 1
    else:
        return -1
comp = random.randint(0, 2)
try:
 user = int(input("enter 0 for rock, 1 for paper, 2 for scissors:"))
except ValueError:
    print("invalid input")
score = check(user, comp)
print("you:", user)
print("computer:", comp)
if score == 0:
    print("tie")
elif score == 1:
    print("you win")
else:
    print("you lose")