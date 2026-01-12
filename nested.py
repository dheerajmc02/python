# for x in range(10,80,10):
#  print (x*x)
# for ch in "python":
#  print (ch)
# for x in range(1,6):
#  print(x)
# fruit=["apple,orange,bannana"]
# for x in fruit:
#  print(x)
#  fruits=["apple","bannana","orange"]
#  for x in fruits:
#   print(x)
#   if x== ("bannana"):
#    break
# class Student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def show(self):
#         print("name",self.name)
#         print("age",self.age)
#     def new_name(self,update_name):
#         self.name=update_name
#         print("update name",self.name)      
# i=0
# while i<6:
#     i+=1
#     if i==3:
#      continue
#     print(i)
# movies=["inception","interstellar","avatar","nun","conjuring"]
# # print first and last movies
# print("first movie",movies[0])
# print("second movie",movies[-1])

# change the scond movies=
# movies[1]="bahubali"
# print("updated list",movies)

# fruits=["apple","banana","mango","orange"]
# fruits.append("grapes")

# fruits.insert(2,"pineaple")
# print("final lisit",fruits)
# marks=["1","2","3","4","5"]
# marks[1]=10
# marks.append("6")
# del marks[3]
# print (marks)
# evenlist=[]
# oddlist=[]
# i=1
# while i<=30:
#  if i%2 ==0:
#   evenlist.append(i)

#  else:
#   oddlist.append(i)

#  i+=1

# print("evenlist",evenlist)
# print("oddlist",oddlist)

# list=[]
# evenlist=[]
# oddlist=[]
# n=int(input("enter the number of elements:"))
# for i in range(n):
#  user_input=int(input("enter a number:"))
#  list.append(user_input)
# print(list)
# for i in list:
#  if i%2==0:
#    evenlist.append(i)
#  else:
#    oddlist.append(i)
# print("even number in the list is", evenlist)
# print("odd number in the list is",oddlist)

# list=[2,2,4,5,6,7,8,9]
# repeat=[]
# for i in list:
#  if list.count(i)==1:
#   repeat.append(i)
# print("unique elemt in a list :",repeat)
# print("total number of unique elements:",len(repeat))
# x=("apple","bannana","cherry")
# y=list(x)
# y[1]="kiwi"
# x=tuple(y)
# print(x)
# xxxxxxx
# thistuple=("apple","bannana","cherry")
# y=list(thistuple)
# y.append("orange")
# y.remove("apple")
# thistuple=tuple(y)
# print(thistuple)
# xxxxxxxx
# thistuple=(1,2,3,4,5)
# print(thistuple[0])
# print(thistuple[-1])
# largest=max(thistuple)
# smallest=min(thistuple)
# print("largest=",largest)
# print("smallest=",smallest)
# print(len(thistuple))
# x=int(input("enter a number"))
# sum=0
# i=1
# while i<=x:
#     sum+=i
#     i+=1
# print('sum',sum)
 
# stri=(input("enter a string"))
# r=""
# for x in stri:
#      r=x+r

# if stri==r:
#     print('palindrome')
# else:
#    print(" not palindrome")


# # stri=amma

# # x=a
# # r=x+r=a+" "=a
# r=a

# x=m

# r=x+r =m+a=ma

# x=m

# r=x+r=m+ma=mma

# x=a

# r=x+r=a+mma=amma
# a=input("enter a string")
# punc="!(){};:'\\\,<>.,/?@#$%^&*_"f
# res=""
# for ele in n:
#     if ele not in punc:
#         res+=ele
# print("string without punctuation:",res)
# n=int(input("enter a number"))
# c=1
# for i in range (1,n+1):
#  c*=i
# print("c=",c)


# n=4
# range(1,n+1)  range(1,5)   1-4  

# 4*3*2*1

# c*=i
# c=c*i
# c=1*1=1
# c=1

# i=2
# c=1*2=2
# c=2

# i=3

# c=2*3=6
# c=6

# i=4
# c=6*4=24
# c=24

# n=int(input ("enter a number"))
# for i in range(2,n):
#     if n%i==0:
#      print(n,'its a prime number')
#      break
# else:
#        print(n,"its not a prime number")
# a=int(input("enter a number"))
# b=int(input("enter a number"))
# a,b=b,a
# print("a=",a)
# print("b=",b) 
# n=int(input("enter number of terms:")) 
# a=0
# b=1
# print("fibonacci series:")
# for i in range (n):
#  print(a,end="")
#  c=a+b
#  a=b
#  b=c
# s=str(input("enter a string"))
# vowels="aeiouAEIOU"
# vowels_list=[]
# for i in s:
#     if i in vowels:
#         vowels_list.append(i)
# print("vowels:",vowels_list)
# print("length of vowels:",len(vowels_list))
# def my_function(farrenheat):
#  return(ferran heat-32)*5/9
# print(farranheat_celcious(77))
# def my_fucntion():
#  print("hello from a fucntion")

# my_fucntion()
# my_fucntion()
# my_fucntion()

# def busbus():
#  return("netcom")
# print(busbus())
# def bus(dheeraj):
#  print("hello",dheeraj)
# bus("dheeraj")

# def menu()
#     print(frame+""+tea)
# menue("coffiee,"tea")88888888888888
# def fucntion(friend,name):
#  print("i have a",friend)
#  print("my",friend+" name is",name)
# fucntion("best friend","dheeraj")
    # 888888888888888888888
# def my_function(person):
#  print("name:",person["name"])
#  print("age:",person["age"])
#  my_person={"name":"emili","age":25}
#  my_function(my_person)
    #    888888888888888888888
# def my_function(x,y):
#     return x+y
# print(my_function(5,3))
# 8888888888
# def my_function(x):
#  if x%2==0:
#   return("even")
#  else:
#   return("odd")
# result=int(input("enter anumber"))
# print(my_function(result))
# 888888888888888
# def my_function(x):
#   return(x*x)
# s=int(input("enter a number"))
# print(my_function(s))
# 888888888888888888
# def my_function(*number):
#   total=0
#   for num in number:
#     total+=num
#   return total
# print(my_function(2,3,4))
# print(my_function(10,30,40))
# print(my_function(7))
# 8888888888888888888
def my_function(*numbers):
  if len(numbers)==0:
    return None
  max_num = numbers[0]
  for num in numbers:
   if num >max_num:
     max_num=num
  return max_num
print(my_function(1,2,3,4,))
# number(9,8,7,6,5)
                  
