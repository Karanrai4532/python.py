# sets in python
value={1,2,3,4,5}
print(value)
print(type(value))

set={"karan",19,False,9.4}
for item in set:
    print(item)

harry=set()
print(type(harry))

# union operation
s1={1,2,4,5,6,9}
s2={3,5,8,7}
print(s1.union(s2))
s1.update(s2)
print(s1)

# inetrsection opertaion
s1={1,5,7,8}
s2={1,3,4,5}
s3=s1.intersection(s2)
print(s3)
s1={1,5,7,8}
s2={1,3,4,5}
s3=s1.intersection_update(s2)
print(s3)

# symmetric_differance
s1={1,5,7,8}
s2={1,3,4,5}
s3=s1.symmetric_difference(s2)
print(s3)

s1={1,5,7,8}
s2={1,3,4,5}
s3=s1.symmetric_difference_update(s2)
print(s3)
#  other methods of set
s1={11,50,7,8}
s2={1,3,4,5}
print(s1.isdisjoint(s2))


s1={1,5,3,4}
s2={1,3,4,5}
print(s1.issuperset(s2))

s1={1,5,3,4}
s1.add(2)
s1.remove(11)
s1.discard(7)
s1.pop()
s1.clear()
print(s1)

s2={1,3,4,5}
del s2
print(s2)