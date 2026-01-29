# os module in python

# making directories using os module in python
import os 
if (not os.path.exists("karan rai")):
  os.mkdir("karan rai")
for i in range(0,10):
  os.mkdir(f"karan rai/Day{i+1}")

# renaming files using os module in python
import os
for i in range(10):
  os.rename(f"karan rai/Day{i+1}", f"karan rai/charpter{i+1}")

# import os
import os
folders=os.listdir("karan rai")
print(folders)

for folder in folders:
    print(os.listdir(f"karan rai/{folder}"))

import os 
cwd = os.getcwd() 
print("Current working directory:", cwd)