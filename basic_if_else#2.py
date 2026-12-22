
# # 1. Check positive, negative, or zero

# num = int(input("Enter a number: "))

# if num > 0:
#     print("Number is positive.")
# elif num < 0:
#     print("Number is negative.")
# else:
#     print("Number is zero.")


# # 2. Check even or odd

# num = int(input("Enter a number: "))

# if num % 2 == 0:
#     print("Number is even.")
# else:
#     print("Number is odd.")


# # 3. Check voting eligibility

# age = int(input("Enter your age: "))

# if age >= 18:
#     print("Eligible for voting.")
# else:
#     print("Not eligible for voting.")


# # 4. Find the greater number

# a = int(input("Enter number a: "))
# b = int(input("Enter number b: "))

# if a > b:
#     print("A is greater.")
# elif b > a:
#     print("B is greater.")
# else:
#     print("Both numbers are equal.")


# 5. Check vowel or consonant

# c = input("Enter a character: ").lower()

# if len(c) == 1 and c.isalpha():
#     if c in "aeiou":
#         print("Character is vowel.")
#     else:
#         print("Character is consonant.")
# else:
#     print("Please enter a single alphabet.")

# find student grade 

# marks =int(input("enter your marks :"))

# if marks >= 90 and marks <=100:
#     grade="A"
# elif marks >=75 and marks <=89 :
#     grade="B"
# elif marks >=50 and marks <=74 :
#     grade="C"
# else:
#     print("fail")

# print(grade)

# Take three numbers and print the largest without using max().

# a=int(input("enter first number : "))
# b=int(input("enter second number : "))
# c=int(input("enter third number : "))

# if a>b and a >c :
#     print("a is greater.")
# elif b>a and b>c:
#     print("b is greater.")
# elif c>a and c>b:
#     print("c is greater.")

# else:
#     print("a,b and c are equal")

# check leap year........................... 

# year =  int(input("enter year :"))

# if year%400==0:
#     print(year,"is leap year.")

# elif year%100==0:
#     print(year,"is not leap year.")

# elif year%4==0:
#     print(year,"is leap year.")
# else:
#     print(year,"is not leap year")

# print the day of the week.........

# num =int(input("enter number (1 to 7) : "))

# if num==1:
#     print("sunday")
# elif num==2:
#     print("monday")
# elif num==3:
#     print("tuesday")
# elif num==4:
#     print("wednesday")
# elif num==5:
#     print("thursday")
# elif num==6:
#     print("friday")
# elif num==7:
#     print("saturday")
# else:
#     print("invalid number ")

a = float(input("enter side a: "))
b = float(input("enter side b: "))
c = float(input("enter side c: "))

if a<=0 or b<=0 or c<=0 :
    print("sides must be positive number.")
elif a+b >c and a+c>b and b+c>a:
    if a==b==c:
        print("equilateral triangle")
    elif a==b or b==c or a==c:
        print("Isosceles triangle")
    else:
        print("Scalene triangle")

else :
    print("triangle cannot be formed.")