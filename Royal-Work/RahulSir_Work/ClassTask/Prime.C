#include<stdio.h>
#include<conio.h>

int isPrime(int no){
    int i,inc=0;
    for (i=1;i<=no;i++){
        if(no%i==0){
            inc++;
        }
    }
    if(inc==2){
        return 1;
    }
    else{
        return 0;
    }
}

int main(){
    int no , flag;
    printf("\nEnter the No : ");
    scanf("%d" , &no);  

    flag = isPrime(no);
    printf("\nIn Main\n");
    if(flag==1){
        printf("\nNumber is Prime");
    }
    else{
        printf("\nNumber is Not Prime");
    }
    getch(); 
}