%{
#include <stdio.h>
%}
%%
. { printf("Character: %c\n", yytext[0]); }
%%
int main() {
    printf("Enter input: ");
    yylex();
    return 0;
}