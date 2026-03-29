#include<stdio.h>
#include<conio.h>

int addFun(){
    int no1 , no2 , ans;
    printf("\nEnter the No1 : ");
    scanf("%d" , &no1);  
    printf("\nEnter the No2 : ");
    scanf("%d" , &no2);
    ans = no1 + no2;
    return ans;
}

int main(){
    int nums ;
    nums = addFun();
    printf("\nIn Main Addition is : %d" , nums);
    getch(); 
}