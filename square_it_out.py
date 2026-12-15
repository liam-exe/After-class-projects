#define a function
def square():
    start=int(input("Enter the start number: "))
    end=int(input("Enter the end number: "))
    list=[]
    squared=[]
    for i in range(start,end+1):
        list.append(i)

    for k in range(len(list)):
        squared_num=list[k]**2
        squared.append(squared_num)

    even=[]
    odd=[]

    for a in range(len(squared)):
        divided_num=squared[a]%2
        if divided_num==0:
            even.append(squared[a])
        else:
            odd.append(squared[a])

    print(f"The even square numbers are {even}")
    print(f"The odd square numbers are {odd}")


square()