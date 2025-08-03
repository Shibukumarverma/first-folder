sum1=sum2=0
a=int(input('enter 1 no.'))
b=int(input('enter 2 no.'))
c=int(input('enter 3 no.'))
sum1=a+b+c
if a!=b and a!=c:
    sum2+=a
if b!=a and b!=c:
    sum2+=b
if c!=a and c!=b:
    sum2+=c 
print(sum1) 
print(sum2)      
