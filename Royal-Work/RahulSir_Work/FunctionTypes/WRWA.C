#include<stdio.h>
#include<conio.h>

int addFun(int no1 , int no2){
    int ans;
    ans = no1 + no2;
    return ans;
}

int main(){
    int no1 , nums , no2;
    printf("\nEnter the No1 : ");
    scanf("%d" , &no1);  
    printf("\nEnter the No2 : ");
    scanf("%d" , &no2);
    nums = addFun(no1 , no2);
    printf("\nIn Main Addition is : %d" , nums);
    getch(); 
}