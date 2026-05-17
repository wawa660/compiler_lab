#include <stdio.h>
void genCode(char *op, char a, char b, char r) {
    printf("%s %c, %c, %c\n", op, r, a, b);
}
int main() {
    printf("Code Generation:\n");
    genCode("ADD", 'a', 'b', 't1');
    genCode("SUB", 't1', 'c', 't2');
    genCode("MUL", 't2', 'd', 't3');
    printf("MOV t3, [result]\n");
    return 0;
}