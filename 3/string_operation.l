%{
#include <stdio.h>
%}
%%
[a-zA-Z]+ { printf("Word: %s, Length: %d\n", yytext, yyleng); }
. ;
%%
int main() {
    printf("Enter strings: ");
    yylex();
    return 0;
}