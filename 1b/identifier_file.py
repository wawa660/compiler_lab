import sys
import re

def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], 'r') as f:
            data = f.read()
    else:
        print("Enter input: ", end="")
        data = sys.stdin.read()
    
    for token in re.findall(r'[a-zA-Z_][a-zA-Z0-9_]*|[0-9]+|[+\-*/=]|[ \t\n]|[.]', data):
        if re.match(r'[a-zA-Z_][a-zA-Z0-9_]*', token):
            print(f"Identifier: {token}")
        elif re.match(r'[0-9]+', token):
            print(f"Number: {token}")
        elif re.match(r'[+\-*/=]', token):
            print(f"Operator: {token}")

if __name__ == "__main__":
    main()