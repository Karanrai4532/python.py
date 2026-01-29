# some important terms in pyhton
# fstring
country="India"
name="Karan Rai"
print(f"hey my name is {name} and i am from {country}")

# docstring
def square(n):
    '''take a number and return of this number.'''
    print(n**2)

square(50)
print(square.__doc__)

# recursion in python
def factorial(n):
    if(n==0 or n==1):
        return 1
    else:
        return n*factorial(n-1)
print(factorial(5))

# using else with loops

for i in range(5):
    print(i+1)
else:
    print("loop ended")

# for my practices

i=4
if (i%2==0):
    print("the number is even .")
else:
    print("the number is odd .")


a=int(input("enter a number:"))
if (a%2==0):
    print("the number is even .")
else:
    print("the number is odd. ")

n=int(input("enter a number:"))

def factorial(n):
    if(n==0 or n==1):
        return 1
    else:
        return n*factorial(n-1)
print(factorial(5))