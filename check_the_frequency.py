test_dict={'Codingal':3,'is':2,'best':2,'for':2,'Coding':1}

print("Welcome to the frequency checker!")
print(f"The original dictionary is {test_dict}")

value=int(input("Enter the value that you want to check its frequency: "))
count=0

for i in test_dict:
    if test_dict[i]==value:
        count=count+1
print(f"{value} has appeared {count} times.")