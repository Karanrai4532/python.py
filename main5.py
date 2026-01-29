# conditional statement in python
# if statement
a=42
b=56
if(b>a):
    print("b is greater than a")

# if else statement
num=18
if (num<0):
    print(" number is negative.")
else:
    print(" number is positive.")

# if else elif statement
num=-7
if (num<0):
    print(" number is negative.")
elif(num==0):
    print("number is zero.")
else:
    print(" number is positive.")

# neated if else elif statement
num=181
if (num<0):
    print(" number is negative.")
elif(num>0):
    print("number is positive.")
    if(num<=10):
        print("number is between 1-10.")
    elif(num>10 and num <=20):
        print("number is betwwen 10-20.")
    else:
        print("number is greater than 20.")
else:
    print("number is zero.")

# even or odd
num=12
if(num%2==0):
    print("numbers is even.")
else:
    print("number is odd.")

#  factorial of a numbers
import math
n=5
print(math.factorial(n))

num=5
fac=1
for i in range(1,num+1):
     fac*=i
     print(fac)

p=4
list=[1,2,3,4,5,6]
if p in list:
    print("yes , the number is present in the list.")
else:
    print("no , the number is not in list .")