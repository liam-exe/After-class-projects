#take user input
total=float(input("Enter the total amount you have to pay: "))
paid=float(input("Enter the amount you paid: "))

#define a user defined function
def due_amount(a,b):
    if a>b:
        due=total-paid
        return due
    elif a<b:
        change=paid-total
        return change
    else:
        print("You have paid the exact amount.\nThere will be no change.")

if total>paid:
    print("You have to pay $",due_amount(total,paid),"more.")    
elif total<paid:
    print("The shopkeeper should return $",due_amount(total,paid),"to you.")
else:
    due_amount(total,paid)

