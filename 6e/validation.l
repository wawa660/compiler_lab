%{
#include <stdio.h>
%}
%%
[0-9]{10} { printf("Mobile: %s (Valid)\n", yytext); }
[a-zA-Z0-9_]+@[a-z]+\.[a-z]+ { printf("Email: %s (Valid)\n", yytext); }
[0-9]{2}[-/][0-9]{2}[-/][0-9]{4} { printf("Date: %s (Valid)\n", yytext); }
[ \t\n] ;
. ;
%%
int main() {
    yylex();
    return 0;
}