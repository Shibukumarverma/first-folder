print("select option")
print("1 to area of circle,2 to perimeter of circle")
operation=int(input("enter any operation of your choice"))
r=int(input("enter radius"))
area=3.14*r**2
perimeter=2*3.14*r
if operation==1:
    if r!=0:
        result=area
        print(result)
    else:
        print(0)    
elif operation==2:
    if r!=0:
        result=perimeter
        print(result)
    else:
        print(0)    
else:
    print("invalid operation")        