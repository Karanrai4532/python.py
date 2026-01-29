# local vs global variables in python

x=10  # global variable
def func():
    y=5   # local variable
    print("local variable:",y)
    print("global variable:",x)
func()  

x=100  # global variable
def func2():
    global x
    x=200  # now x is a global variable
    y=500   # local variable
    print("local variable:",y)
    print("global variable:",x)
func2() 

# is vs == in python

# = tells us the  'value'
# is tells us the  'the exact locatin in memory'

a=[1,2,3]
b=[1,2,3]
print(a==b)  # True
print(a is b)  # False

# for example: we have two i phones17 but both are different phones but having same features.

a="karan"
b="karan"
print(a==b)  # True
print(a is b)  # True

c=4
d=4
print(c==d)  # True
print(c is d)  # True