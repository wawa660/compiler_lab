#include <stdio.h>
#include <ctype.h>
char expr[100], *p;
void E(), T(), F();
void match(char t) {
    if (*p == t) p++;
    else { printf("Error\n"); exit(0); }
}
void F() {
    if (isdigit(*p)) p++;
    else if (*p == '(') { p++; E(); match(')'); }
    else { printf("Error\n"); exit(0); }
}
void T() {
    F();
    while (*p == '*' || *p == '/') {
        p++; F();
    }
}
void E() {
    T();
    while (*p == '+' || *p == '-') {
        p++; T();
    }
}
int main() {
    printf("Enter expression: ");
    scanf("%s", expr);
    p = expr;
    E();
    if (*p == '\0') printf("Valid\n");
    else printf("Error\n");
    return 0;
}