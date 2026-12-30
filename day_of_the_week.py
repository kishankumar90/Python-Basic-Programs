# triangle_type_checker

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
