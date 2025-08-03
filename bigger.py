a=int(input("enter 1 number"))
b=int(input("enter 2 number"))
c=int(input("enter 3 number"))
if a>b:
    if a>c:
        print("a is bigger",a)
elif b>c:
    if b>a:
        print("b is bigger",b)
elif c>a:
    if c>b:
        print("c is bigger",c)
else: 
    print("all no. are same")                               