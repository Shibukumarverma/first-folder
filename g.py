for row in range(6):
    for col in range(4):
        if (row==0 or row==5 or ( row==4 and (col!=1 and col!=2))or(row==3 and col!=1) ) or (col==0):
            print("*",end=" ")
        else:
            print(end="  ")
    print()            