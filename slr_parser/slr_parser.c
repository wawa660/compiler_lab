#include <stdio.h>
#include <string.h>
char prod[3][20] = {"S->aSbS", "S->bSaS", "S->ε"};
char stack[20] = "$";
char input[20];
int top = 0;
int action[6][4] = {{1,2,0,0}, {0,0,3,4}, {0,0,5,5}, {1,2,0,0}, {0,0,5,5}, {0,0,0,0}};
void shift(int s) { stack[++top] = s + '0'; }
void reduce(int r) { top -= 3; stack[++top] = 'S'; }
int main() {
    printf("Enter input (e.g., abab): ");
    scanf("%s", input);
    strcat(input, "$");
    int i = 0;
    while (i < strlen(input)) {
        int s = stack[top] - '0';
        if (action[s][0] == 1) { shift(1); printf("Shift a\n"); }
        else if (action[s][1] == 2) { shift(2); printf("Shift b\n"); }
        else if (action[s][2] == 3 || action[s][3] == 4) { reduce(0); printf("Reduce S->aSbS\n"); }
        else if (action[s][3] == 5) { reduce(1); printf("Reduce S->bSaS\n"); }
        else if (action[s][2] == 5) { reduce(2); printf("Reduce S->epsilon\n"); }
        else { printf("Accept\n"); break; }
        i++;
    }
    return 0;
}