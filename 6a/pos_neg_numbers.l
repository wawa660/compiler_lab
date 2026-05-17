%{
#include <stdio.h>
int pos = 0, neg = 0;
%}
%%
[0-9]+ { pos++; }
-[0-9]+ { neg++; }
[ \t\n] ;
. ;
%%
int main() {
    yylex();
    printf("Positive: %d, Negative: %d\n", pos, neg);
    return 0;
}