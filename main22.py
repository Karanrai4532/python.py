# lambda function in python

def square(x):
    return x*x
print(square(5))
# or
square=lambda x:x*x
duble=lambda x:x*2
factorial=lambda x:1 if x==0 or x==1 else x*factorial(x-1)
print(square(6))
print(duble(6))
print(factorial(5))

# map() function in python
list1=[1,2,3,4,5]
newlist=list(map(lambda x:x*x,list1))
print(newlist)

list1=[1,2,3,4,5]
newlist=list(map(lambda x:x*x*x,list1))
print(newlist)

# filter() function in python
list2=[1,2,3,4,5,6,7,8,9,10]
evenlist=list(filter(lambda x:x%2==0,list2))
print(evenlist)

list2=[1,2,3,4,5,6,7,8,9,10]
newlist2=list(filter(lambda x:x>5,list2))
print(newlist2)

# reduce() function in python
from functools import reduce
list3=[1,2,3,4,5]
sum=reduce(lambda x,y:x+y,list3)
print(sum)