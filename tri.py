str=input("enter string: ")
lg=len(str)
for i in range(lg):
    for j in range(i+1):
        print(str[j],end=" ")
    print()     