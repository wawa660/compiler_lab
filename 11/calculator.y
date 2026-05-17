%{
#include <stdio.h>
%}
%token NUM
%left '+' '-'
%left '*' '/'
%%
S: E { printf("Result: %d\n", $1); }
 ;
E: E '+' E { $$ = $1 + $3; }
 | E '-' E { $$ = $1 - $3; }
 | E '*' E { $$ = $1 * $3; }
 | E '/' E { $$ = $1 / $3; }
 | '(' E ')' { $$ = $2; }
 | NUM
 ;
%%
int main() {
    return yyparse();
}
int yyerror() {
    printf("Error\n");
    return 0;
}