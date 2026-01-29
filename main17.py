list=[1,2,3,4,5,67,8,9]
for i in list:
    print(i)
    if i==5:
        print("karan,awsome!")



marks=[85,90,78,92,]
for mark in marks:
    print(mark)
    if(mark==90):
        print("excellent!")


# enumerate example: for printing index along with element at same time
fruits=["apple","banana","mango","grapes"]
for index,fruit in enumerate(fruits):
    print(index,fruit)

fruits=["apple","banana","mango","grapes"]
for index,fruit in enumerate(fruits,start=1):
    print(index,fruit)