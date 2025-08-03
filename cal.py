print("select option")
print("1 for sum,2 to subtract,3 to multiply,4 to divide")
operation=int(input("enter operation of your choice"))
a=float(input("enter first no."))
b=float(input("enter second no."))
if operation==1:
    result=a+b
    print(result)
elif operation==2:
    result=a-b
    print(result)
elif operation==3:
    result=a*b
    print(result)
elif operation==4:
    if b!=0:
        result=a/b
        print(result) 
    else:
        print("not defined")       
else:
    print("invalid operation")