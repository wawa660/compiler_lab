%{
#include <stdio.h>
int chars = 0, words = 0, lines = 0;
%}
%%
[a-zA-Z0-9_]+ { words++; chars += yyleng; }
\n { lines++; chars++; }
[ \t] { chars++; }
. { chars++; }
%%
int main() {
    yylex();
    printf("Chars: %d, Words: %d, Lines: %d\n", chars, words, lines);
    return 0;
}