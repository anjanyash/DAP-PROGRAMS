#include <stdio.h>
#include <stdlib.h> 
int main() 
{
    int num, reversed = 0, is_negative = 0;   
    printf("Enter a number: ");
    scanf("%d", &num);   
    if (num < 0) 
    {
        is_negative = 1;
        num = abs(num);  
    while (num != 0)
     {
        int digit = num % 10;
        reversed = reversed * 10 + digit;
        num /= 10;
    }  
    if (is_negative) 
    {
        reversed = -reversed;
    }
    printf("Reversed number: %d\n", reversed);

    return 0;
}
