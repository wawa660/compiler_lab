%{
#include <stdio.h>
%}
%%
[Aa][a-zA-Z]* { printf("Starts with A: %s\n", yytext); }
[a-zA-Z]+ { printf("Other: %s\n", yytext); }
[ \t\n] ;
. ;
%%
int main() {
    yylex();
    return 0;
}