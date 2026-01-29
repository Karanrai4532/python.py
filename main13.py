# way to search the items in the list.
numbers = [1, 2, 3, 4, 5]
target = 5

for num in numbers:
    if num == target:
        print(f"Found {target}!")
        break
else:
    # This block executes if the loop finishes without a break
    print(f"{target} not found in the list.")



target=int(input("enter a number:"))
numbers =[1,2,3,4,5]
if numbers ==target:
    print(f"found {target}!")
else:
    print(f"{target} not found in the list.")
