%{
#include <stdio.h>
%}
%%
[0-9]+ { printf("Number: %s\n", yytext); }
[a-zA-Z_][a-zA-Z0-9_]* { printf("Identifier: %s\n", yytext); }
[+\-*/=()<>,;] { printf("Operator/Delimiter: %s\n", yytext); }
[ \t\n] ;
. ;
%%
int main() {
    yylex();
    return 0;
}