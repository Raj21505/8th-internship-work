#include<stdio.h>
#include<conio.h>

void addFun(int no1 , int no2){
    int ans;
    ans = no1 + no2;
    printf("\nAddition is : %d" , ans);
}

int main(){
    int no1 , no2;

    printf("\nEnter the No1 : ");
    scanf("%d" , &no1);
    
    printf("\nEnter the No2 : ");
    scanf("%d" , &no2);

    addFun(no1,no2);
    getch(); 
}