
#include <stdio.h>

int main() {
    int a, b, c;

    printf("Enter a number:");
    scanf("%d%d%d", &a, &b, &c);

    if (a > b && a > c)
        printf("Greatest = %d", a);
    else if (b > c)
        printf("Greatest = %d", b);
    else
        printf("Greatest = %d", c);

    return 0;
}

#include <stdio.h>

int main() {
    int n;

    printf("Enter a number: ");
    scanf("%d", &n);

    if (n % 2 == 0)
        printf("Even");
    else
        printf("Odd");

    return 0;
}

#include <stdio.h>

int main() {
    char ch;

    printf("Enter a character: ");
    scanf(" %c", &ch);

    if (ch >= 'A' && ch <= 'Z')
        printf("Uppercase");
    else
        printf("Not Uppercase");

    return 0;
}

#include <stdio.h>

int main() {
    char ch;

    printf("Enter a character: ");
    scanf(" %c", &ch);

    if (ch=='a' || ch=='e' || ch=='i' || ch=='o' || ch=='u' ||
        ch=='A' || ch=='E' || ch=='I' || ch=='O' || ch=='U')
        printf("Vowel");
    else
        printf("Consonant");
    return 0;
}














