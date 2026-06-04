# str1 ="krishna \n is a data engineer"
# str2 ="krishna \t is a data engineer"


# print(str1)
# print(str2)

# concatenation

# a = "krishna "
# b= "sharma"

# c= a+b
# # print(c)
# print(len(c))

# Indexing

# str = "krishna"

# print(str[0])

# Slicing --Accesing part of string

# str = "krishna"

# # slice = str[1:3]

# slice = str[0:-1]

# print(slice)

# String Functions

# a= "i am a data engineer"

# print(a.endswith("er"))
# print(a.capitalize())
# print(a.replace("i","M"))
# print(a.find("am")) # retuns first index of first occurance
# print(a.count("a")) # count the occuranc of substr in a string
# print(a.title())


# name = input("enter f name : ")

# leng = len(name)
# print(leng)

# a = input("enter your str : ")

# b = a.count("s")

# print(b)

# Conditional statement

# Syntax
# if-elif-else

# age = int(input("enter your age : "))

# if(age >= 18):
#     print("you can apply for license")
# elif(age<18):
#     print("minor : not eligible for license")

# g = int(input("enter your percentage : "))

# if(g>=90):
#     print("A")
# elif(90>g>=80):
#     print("B")
# elif(80>g>=70):
#     print("C")
# elif(g<70):
#     print("D")
# else:
#     print("Not qualify")

# num = int(input("enter you num : "))

# if(num % 2 ==0):
#     print("even")
# else:
#     print("odd")

# a= int(input("enter first num : "))
# b= int(input("enter second num : "))
# c= int(input("enter third num : "))

# if(a>b and a>b):
#     print("a is greatest : " , a)
# elif(b>a and b>c):
#     print("b is greatest : " , b)
# elif(c>a and c>b):
#     print("c is greatest : ", c)
    

num = int(input("enter num : "))
if(num % 7==0):
    print("mutiple of 7")
else:
    print("not the mutiple of seven")
