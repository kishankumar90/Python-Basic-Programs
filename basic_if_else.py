
# 1. Check positive, negative, or zero

num = int(input("Enter a number: "))

if num > 0:
    print("Number is positive.")
elif num < 0:
    print("Number is negative.")
else:
    print("Number is zero.")


# 2. Check even or odd

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Number is even.")
else:
    print("Number is odd.")


# 3. Check voting eligibility

age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible for voting.")
else:
    print("Not eligible for voting.")


# 4. Find the greater number

a = int(input("Enter number a: "))
b = int(input("Enter number b: "))

if a > b:
    print("A is greater.")
elif b > a:
    print("B is greater.")
else:
    print("Both numbers are equal.")


# 5. Check vowel or consonant

c = input("Enter a character: ").lower()

if len(c) == 1 and c.isalpha():
    if c in "aeiou":
        print("Character is vowel.")
    else:
        print("Character is consonant.")
else:
    print("Please enter a single alphabet.")
