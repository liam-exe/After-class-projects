import math

print("Choose an operation")
print("1) GCD of 2 numbers")
print("2) Round a number up or down")
print("3) Find the square root of any number")
print("4) LCM of a number")
choice=int(input("Enter your choice: "))

if choice==1:
    num1=int(input("Enter the first number: "))
    num2=int(input("Enter the second number: "))
    print(f"The GCD of {num1} and {num2} is",math.gcd(num1,num2))
elif choice==2:
    a=float(input("Enter a decimal number: "))
    print("1) Round up\n2) Round down")
    choice2=int(input("Enter your choice: "))
    if choice2==1:
        print("Result:",math.ceil(a))
    elif choice2==2:
        print("Result:",math.floor(a))
    else:
        print("Option not available")
elif choice==3:
    b=int(input("Enter an integer: "))
    print(f"Square root of {b} is",math.sqrt(b))
elif choice==4:
    x=int(input("Enter a number: "))
    y=int(input("Enter a number: "))
    print(f"LCM of {x} and {y} is",math.lcm(x,y))
else:
    print("Choice not available!")
