#include<stdio.h>
#include<conio.h>

void addFun(){
    int no1 , no2 , ans;

    printf("\nEnter the No1 : ");
    scanf("%d" , &no1);
    
    printf("\nEnter the No2 : ");
    scanf("%d" , &no2);

    ans = no1 + no2;

    printf("\nAddition is : %d" , ans);
}

void main(){
    addFun();
    getch();
}