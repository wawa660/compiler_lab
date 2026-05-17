%{
#include <stdio.h>
int yywrap() { return 1; %}
%}
%%
S: 'x' { printf("Valid\n"); };
%%
int main() {
    printf("Enter 'x': ");
    yyparse();
    return 0;
}