#include <stdio.h>
void constantFolding() {
    printf("Optimization: Constant Folding\n");
    printf("t1 = 5 + 10 => t1 = 15\n");
}
void deadCodeElimination() {
    printf("Optimization: Dead Code Elimination\n");
    printf("Removed unreachable code\n");
}
void commonSubexpr() {
    printf("Optimization: Common Subexpression Elimination\n");
    printf("t1 = a + b; t2 = a + b => t2 = t1\n");
}
int main() {
    constantFolding();
    deadCodeElimination();
    commonSubexpr();
    return 0;
}