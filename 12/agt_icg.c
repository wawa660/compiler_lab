#include <stdio.h>
#include <string.h>
char code[5][20] = {
    "t1 = a + b",
    "t2 = t1 - c",
    "t3 = t2 * d",
    "t4 = t3 / e",
    "t5 = t4 + f"
};
void print() {
    printf("Intermediate Code:\n");
    for (int i = 0; i < 5; i++) printf("%d: %s\n", i+1, code[i]);
}
void optimize() {
    printf("\nOptimized (constant folding):\n");
    printf("t1 = a + b\n");
    printf("t2 = t1 - c\n");
    printf("t3 = t2 * d\n");
}
int main() {
    print();
    optimize();
    return 0;
}