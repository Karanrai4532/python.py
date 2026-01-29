# Exception handling in python
try:
    numerator = 10
    denominator = 2
    result = numerator / denominator # This line raises a ZeroDivisionError
    print(result)
except ZeroDivisionError:
    print("Error: Denominator cannot be 0.")
    
print("Program continues to run smoothly after the error.")


try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result = a / b
    print("The result is:", result)
except ZeroDivisionError:
    print("Error: You cannot divide by zero.")

finally:
    print("Execution of the try-except block is complete.")

try:
    l=[1,2,3,4,5,6]
    index=int(input("enter an index:"))
    print(l[index])
except IndexError:
    print("Error: Index out of range.")
finally:
    print("Execution of the try-except block is complete.")


p=4
list=[1,2,3,4,5,6]
if p in list:
    print("yes , the number is present in the list.")
else:
    print("no , the number is not in list .")

# raising custom error

age=int(input("enter your age :"))
if age<18:
    raise ValueError("age is less than 18 , you are not eligible to vote.")
else:
    print("you are eligible to vote.")



try:
     l=[1,2,3,4]
     reply=int(input("enter your option (1-4):"))
     print("l[reply]")
except IndexError:
     print("Error: opertion is out of range")