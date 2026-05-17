%{
#include <stdio.h>
%}
%%
[0-9]+ {
    int n = atoi(yytext);
    printf("%d is %s\n", n, n % 2 ? "Odd" : "Even");
}
[ \t\n] ;
. ;
%%
int main() {
    yylex();
    return 0;
}