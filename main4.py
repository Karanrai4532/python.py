cake="applecake"
print(cake[0:5])
# print(cake[0:7])
print(cake[0:-2])

# operation on string
a = "karan welcome to python !!! "
print(len(a))
print(a.upper())
print(a.lower())
print(a.rstrip("!"))
print(a.replace("karan","john"))
print(a.split(" "))
print(a.capitalize())
str1="welcome to console !!!"
print(str1.endswith("to",4,10))
print(str1.endswith("!!!"))
print(str1.find("console"))
print(str1.count("welcome"))
str2="welcome "
print(str2.isalpha())
print(str2.isalnum())
print(str2.islower())
print(str2.isprintable())
print(str2.istitle())
print(str2.startswith("welcome"))
print(str2.swapcase())
print(str2.title())

country="India"
name="Karan Rai"
print(f"hey my name is {name} and i am from {country}")