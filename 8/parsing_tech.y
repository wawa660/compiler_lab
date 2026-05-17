%{
#include <stdio.h>
%}
%token NUM
%%
E: E '+' T { printf("Parsed\n"); }
 | T
 ;
T: T '*' F
 | F
 ;
F: NUM
 ;
%%
int main() {
    yyparse();
    return 0;
}
int yyerror(char *s) {
    printf("Error: %s\n", s);
    return 0;
}