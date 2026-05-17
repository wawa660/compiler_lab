#include <stdio.h>
void genTAC(char op, char a, char b, char *res) {
    printf("%c = %c %c %c\n", *res, a, op, b);
}
int main() {
    char r = 't';
    genTAC('+', 'a', 'b', &r);
    return 0;
}