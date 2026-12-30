

# 1.find student grade ..........

marks =int(input("enter your marks :"))

if marks >= 90 and marks <=100:
    grade="A"
elif marks >=75 and marks <=89 :
    grade="B"
elif marks >=50 and marks <=74 :
    grade="C"
else:
    grade="fail"

print(grade)

# 2.Take three numbers and print the largest without using max().

a=int(input("enter first number : "))
b=int(input("enter second number : "))
c=int(input("enter third number : "))

if a>=b and a>=c :
    print("a is greater.")
elif b>=a and b>=c:
    print("b is greater.")
elif c>=a and c>=b:
    print("c is greater.")

else:
    print("a,b and c are equal")

# 3.check leap year........................... 

year =  int(input("enter year :"))

if year%400==0:
    print(year,"is leap year.")

elif year%100==0:
    print(year,"is not leap year.")

elif year%4==0:
    print(year,"is leap year.")
else:
    print(year,"is not leap year")

# 4.print the day of the week.........

num =int(input("enter number (1 to 7) : "))

if num==1:
    print("sunday")
elif num==2:
    print("monday")
elif num==3:
    print("tuesday")
elif num==4:
    print("wednesday")
elif num==5:
    print("thursday")
elif num==6:
    print("friday")
elif num==7:
    print("saturday")
else:
    print("invalid number ")
