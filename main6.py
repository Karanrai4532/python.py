# loops in python

# for loop
a=int(input("enter a number:"))
for i in range(10):
    print(a,"x",i+1,"=",a*(i+1))

name="Karan rai"
for i in name:
    print(i)

colors=["red","blue","pink","green"]
for color in colors:
    print(color)
    for i in colors:
       print(i)

for i in range(10):
  print("5x",i+1,"=",5*(i+1))
# while loop

i=5
while(i<10):
    print(i)
    i=i+1

i=0
while(i<10):
    print(i)
    i=i+1

count=5
while(count>0):
    print(count)
    count=count-1

# using else with while loop

num=1
while(num<5):
    print(num)
    num=num+1
else:
    print("loop ended")