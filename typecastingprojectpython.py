# Implicit type conversion:
a="233"
b=23.3
print(type(a))
print(type(b))

a=int(a)
print("after coversion",type(a))
c=a+b
print(c)
print(type(c))


#Problem Solving:
# 1. Write a program to display a person's name,age,address in three different lines?
name= "Aniket nagare"
age=24
address="Bhandup(w)"
print(name)
print(age)
print(address)

# 2. Write a program to swap two variables?
#method 1
x=12
y=13
temp=x
print(temp)
x=y
print(x)
y=temp
print(y)
print("value of x is",x)
print("value of y is",y)

#method 2
a=30
b=40
a,b=b,a  #(this value is swap the variable left to right and right to left)
print(b)
print(a)

# 3. Write a program to convert a float into integer?
a=34.4
print(type(a))
a=int(a)
print(type(a))
print(a)

# 4. Write a program to take details from a student for ID card and then print it in different lines?
name= input("Enter student name:")
age=int(input("Enter the student age:"))
grade=input("Enter the student grade:")
email=input("Enter the student email:")
ph_no=input("Enter the student parent ph_no:")
print(name)
print(age)
print(grade)
print("email:",email)
print("phone number:",ph_no)

# 5. Write a program to take an user input as integer then convert it to float?
a=int(input("Enter the nimber here:"))
print(a)
print(type(a))
a=float(a)
print("after conversion",a)
print(type(a))