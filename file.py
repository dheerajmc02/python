f=open("demo.txt")
print(f.read())
with open("demo.txt","w") as f:
    f.write("i have delete the content")
f= open("demo.txt")    
print(f.read())  
import os
os.remove(demo.txt)  