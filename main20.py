# file handling in python
# read(r)
f=open ('main.txt','r')
text=f.read()
print(text)
f.close()

# write (w)
f=open('main.txt','w')
f.write("hello world!")
f.close()

# append (a)
f=open('main.txt','a')
f.write("hello world!")
f.close()


with open ('main.txt','r') as f:
    f.write("karan rai")