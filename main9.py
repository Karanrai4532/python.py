# Lists in python

list= [1,2,3,4,5,6,7,8,9,"karan",True] 
print(list)
# # indexing
print(list[5])
print(list[3])
print(list[9])
print(list[0:6])
print(list[-1])

if 5 in list:
    print("yes,5 is present in the list")
else:
    print("no,5 is not present in the list")

#  operations on list
Marks=[45,90,34,1,2,3,4,1,5,6,7,1,8]
Marks.append(10)
Marks.sort()
Marks.reverse()
Num=[777,888,999]
k=Marks+Num
print(k)
Marks.extend(Num)
Marks.insert(95,555)
print(Marks.count(1))
print(Marks.index(3))
print(Marks)

# Tuples in python
tuple= (1,2,3,4,5,6,7,8,9,"karan",True)
print(tuple)
# indexing
print(tuple[5])
print(tuple[3])
print(tuple[9])
print(tuple[0:6])
print(tuple[-1])
if 5 in tuple:
    print("yes,5 is present in the tuple")
else:
    print("no,5 is not present in the tuple")

# tuple maniplation
fruit = ("apple","banana","mango","ornage")
temp=list(fruit)
temp.append("kiwi")          
temp.pop[2]                 
temp[2]="watermelon"         
fruit=tuple(temp)
print(fruit)

# adding two tuples
city1=("patna","goa")
city2=("shimla","ladkh")
northcity=city1+city2
print(northcity)

# indexing()
l = (0,1,2,3,4,5,1,2,3,1,2,5)
res=l.count(5)
res=l.index(3)
res=l.index(3,4,8)
print(res)
