# using import statement in python

import math
result = math.sqrt(16)
print("Square root calculated.",result)

from math import sqrt,pi
result = sqrt(25)
print("Square root is:",result)
print("Value of pi is:",pi)

from math import *
result = sqrt(25)
print("Square root is:",result)
print("Value of pi is:",pi)


import math as m
result = m.factorial(5)
print("Factorial is:",result)



import math
print(dir(math))
print(math.pi)


from main8 import sum
import math
sum()


# def average(*numbers):
#     sum=0
#     for i in numbers:
        
#         sum=sum+i
#         return sum/len(numbers)
    

# c=average(2,4,6)
# print(c)  



