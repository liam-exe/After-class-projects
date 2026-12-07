#define functions
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def multiply(a,b):
    return a*b
def div(a,b):
    return a/b

try:
    print("Python Calculator")
    print("Choose which operation you want to do.")
    print("1) addition\n2) subtraction\n3) multiplication\n4) division")
    choice=int(input("Enter your choice: "))
    num1=int(input("Enter the first number: "))
    num2=int(input("Enter the second number: "))

    if choice==1:
        print(f"The sum of {num1} and {num2} is",add(num1,num2))
    elif choice==2:
        print(f"The difference between {num1} and {num2} is",sub(num1,num2))
    elif choice==3:
        print(f"{num1} times {num2} is",multiply(num1,num2))
    elif choice==4:
        print(f"{num1} divide by {num2} is",div(num1,num2))
    else:
        print("Option not available.")
        
#handle errors
except ZeroDivisionError:
    print("Cannot divide by zero!")

except ValueError:
    print("Your input is not a whole number!")

finally:
    print("Thank you for using the Python Calculator!")