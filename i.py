for row in range(5):
    for col in range(4):
        if row==0 or row==4 or col==1:
            print("*",end=" ")
        else:
            print(end="   ")
    print()            