import sys
import re

tokens = ('IDENTIFIER', 'NUMBER', 'OPERATOR')

def t_IDENTIFIER(t):
    r'[a-zA-Z_][a-zA-Z0-9_]*'
    print(f"Identifier: {t.value}")
    return t

def t_NUMBER(t):
    r'[0-9]+'
    print(f"Number: {t.value}")
    return t

def t_OPERATOR(t):
    r'[+\-*/=]'
    print(f"Operator: {t.value}")
    return t

def t_space(t):
    r'[ \t]+'
    pass

def t_newline(t):
    r'\n+'
    pass

def t_error(t):
    r'.'
    pass

def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], 'r') as f:
            data = f.read()
    else:
        print("Enter input: ", end="")
        data = sys.stdin.read()
    
    lexer = re.compile(r'[a-zA-Z_][a-zA-Z0-9_]*|[0-9]+|[+\-*/=]|[ \t\n]|[.]')
    
    for match in re.finditer(r'[a-zA-Z_][a-zA-Z0-9_]*|[0-9]+|[+\-*/=]|[ \t\n]|[.]', data):
        token = match.group()
        if re.match(r'[a-zA-Z_][a-zA-Z0-9_]*', token):
            print(f"Identifier: {token}")
        elif re.match(r'[0-9]+', token):
            print(f"Number: {token}")
        elif re.match(r'[+\-*/=]', token):
            print(f"Operator: {token}")

if __name__ == "__main__":
    main()