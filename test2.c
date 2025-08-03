#include <stdio.h>
void main()
{int a1[],a2[],a3[],i,j,temp;
printf("enter 5 numbers for a1: ")
for(i=0;i<5;i++)
{   scanf("%d",&a1[i]);}
printf("enter 9 no. for a2 : ")
for(i=0;i<10;i++){
scanf("%d",&a2[i]);}
        a3[]=a1[]+a3[i];
        for (i=0;i<14;i++){
            for(j=i+1;j<15;j++)
            {if (a3[i]>a3[j])
            {temp=a2[i];
            a2[i]=a3[j];
            a3[j]=temp;}
            }}
            printf("\n sorted array ");
            for(i=0;i<15;i++){printf("\n %d",a3[]);}
        }