print("walid",4+1)
print(3+4)

name = "walid"
age = 24

print("my name is " + name + " and my age is " + str(age))
print(f"my name is {name} and my age is {age}")

if(age > 18):
    print("you are adult")
    print("you are adult")
else:
    print("you are not adult")
    print("you are not adult")
print("end of condition")

age = "4h"
print(age)

try:
    age = int(age)
    print(age)
except ValueError:
    print("age must be a number")

n = input("enter a number: ")
while (not n.isdigit()) or (int(n) < 0):
    print("please enter a valid number")
    n = input("enter a number: ")
print(f"you entered {n}")

array = []
for i in range(int(n)):
    a= int(input("enter a number: "))
    array.append(a)
print(array)

n= str(input("enter a string: "))
while len(n) < 5:
    print("please enter a string with at least 5 characters")
    n = str(input("enter a string: "))
print(f"you entered {n}")