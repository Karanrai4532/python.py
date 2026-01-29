# realines() function in file handling python
f=open('main.txt','r')
while True:
    line=f.readlines()
    if not line:
        break
    print(line)

# writelines() function in file handling python
f=open('main.txt','w')
lines=["karan rai\n","i am a programmer\n","i love coding\n"]
f.writelines(lines)
f.close()

# seek() function

with open ('main.txt','r') as f:
    f.seek(10)
    text=f.read()
    print(text)

# tell() function
with open ('main.txt','r') as f:
    text=f.read(10)
    position=f.tell()
    print("current position:",position)

# truncate() function

with open ('main.txt','w') as f:
    f.write("hello world! welcome to python programming.")
    f.truncate(20)

with open ('main.txt','r') as f:
    text=f.read()
    print(text)