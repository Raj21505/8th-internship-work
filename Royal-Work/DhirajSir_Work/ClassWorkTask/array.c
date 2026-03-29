#include<stdio.h>
#include<conio.h>
#define ROW 30
#define COL 30

int a[ROW][COL],b[ROW][COL],c[ROW][COL]={0};
int r1,r2,c2,c1;
void scanArray();
void displayArray();
void add();
void sub();
void mul();
void menu();

void main(){
    int i,j,k;
    int choice;

    clrscr();
    scanArray();
    displayArray();

    while(1){
        menu();
        printf("\nEnter the choice : ");
        scanf("%d" , &choice);
        switch (choice)
        {
        case 1:
            add();
            break;
        case 2:
            sub();
            break;
        case 3:
            mul();
            break;
        case 7:
            exit(0);
            break;
        default:
            break;
        }
        getch();
    }
}

void menu(){
    printf("\n1------>add");
    printf("\n2------>subtract");
    printf("\n3------>multiply");
    printf("\n4------>divide");
    printf("\n5------>sort the array");
    printf("\n6------>search the array");
    printf("\n7------>exit");
}

void scanArray(){
    int i , j;
    printf("\nEnter the number of rows and columns you need for 1st array.");
    printf("\nRows :");
    scanf("%d" , &r1);
    printf("\nColumns :");
    scanf("%d" , &c1);
    printf("\n\nEnter the number of rows and columns you need for 2nd array.");
    printf("\nRows :");
    scanf("%d" , &r2);
    printf("\nColumns :");
    scanf("%d" , &c2);
    if (r1>30 || c1>30 || r2>30 || c2>30)
    {
        printf("\nThe Size cannot go above 30");
    }
    else{
        printf("\nEnter %d the value of first matrix: " , r1*c1);
        for (i = 0; i < r1; i++)
        {
            for (j = 0; j < c1; j++)
            {
                printf("\nEnter the value of a[%d][%d] : ",i,j);
                scanf("%d" , &a[i][j]);
            }        
        }
        printf("\nEnter %d values for 2nd matrix",r2,c2);
        for (i = 0; i < r2; i++)
        {
            for (j = 0; j < c2; j++)
            {
                printf("\nEnter the value of b[%d][%d] : ",i,j);
                scanf("%d" , &b[i][j]);
            }        
        }
    } 
}

void displayArray(){
    int i , j;
    printf("\nThe first matrix is : \n");
    for (i = 0; i < r1; i++)
    {
        for (j = 0; j < c1; j++)
        {
            printf("%d\t" , a[i][j]);
        }
        printf("\n");
    }
    printf("\nThe second matrix is : \n");
    for (i = 0; i < r2; i++)
    {
        for (j = 0; j < c2; j++)
        {
            printf("%d\t" , b[i][j]);
        }
        printf("\n");
    }
}