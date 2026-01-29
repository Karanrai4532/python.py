# function in python

# sum of numbers
def sum(a,b):
    print("the sun of numbers is:",a+b)
sum(3,5)

# gerater numbers
def greater(a,b):
    if(a>b):
        print("1st no. is greater.")
    else:
        print("2nd no. is greater")
a=4
b=6
greater(a,b)

c=6
d=8
greater(c,d)
# Argument of function

# average of numbers
def average(a,b):
    print("average is:",(a+b)/2)

a=3
b=9
average(a,b)

def average(a,b):
    print("average is:",(a+b)/2)

a=3
b=9
average(10,8)

def average1(a=2,b=6):
    print("average1 is:",(a+b)/2)

average1()

def average(*numbers):
    for i in numbers:
        sum=0
        sum=sum+i
        print("average is :",sum/len(numbers))

average(2,4,6)

def average(*numbers):
    for i in numbers:
        sum=0
        sum=sum+i
        return sum/len(numbers)
    

c=average(2,4,6)
print(c)