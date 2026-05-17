#include <stdio.h>
#include <string.h>
char stack[100], expr[100];
int top = -1;
char pop() { return stack[top--]; }
void push(char c) { stack[++top] = c; }
int precedence(char c) {
    if (c == '+' || c == '-') return 1;
    if (c == '*' || c == '/') return 2;
    return 0;
}
void main() {
    printf("Enter expression: ");
    scanf("%s", expr);
    for (int i = 0; i < strlen(expr); i++) {
        if (isalnum(expr[i])) printf("%c ", expr[i]);
        else if (expr[i] == '(') push(expr[i]);
        else if (expr[i] == ')') { while (stack[top] != '(') printf("%c ", pop()); pop(); }
        else {
            while (top >= 0 && precedence(stack[top]) >= precedence(expr[i]))
                printf("%c ", pop());
            push(expr[i]);
        }
    }
    while (top >= 0) printf("%c ", pop());
    printf("\n");
}