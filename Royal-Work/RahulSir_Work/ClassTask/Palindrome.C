#include <stdio.h>
#include <conio.h>

int isPalindrome(int no)
{
    int rev = 0, dup, rem;
    dup = no;
    while (no > 0)
    {
        rem = no % 10;
        rev = rev * 10 + rem;
        no = no / 10;
    }
    if (dup == rev)
    {
        return 1;
    }
    else
    {
        return 0;
    }
}

int main()
{
    int no, flag;
    printf("\nEnter the No : ");
    scanf("%d", &no);

    flag = isPalindrome(no);
    printf("\nIn Main\n");
    if (flag == 1)
    {
        printf("\nNumber is Palindrome");
    }
    else
    {
        printf("\nNumber is Not Palindrome");
    }
    getch();
}