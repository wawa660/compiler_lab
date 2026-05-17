def precedence(c):
    if c in '+-':
        return 1
    if c in '*/':
        return 2
    return 0

def main():
    expr = input("Enter expression: ")
    stack = []
    output = []
    
    for c in expr:
        if c.isalnum():
            output.append(c + ' ')
        elif c == '(':
            stack.append(c)
        elif c == ')':
            while stack and stack[-1] != '(':
                output.append(stack.pop() + ' ')
            stack.pop()
        else:
            while stack and stack[-1] != '(' and precedence(stack[-1]) >= precedence(c):
                output.append(stack.pop() + ' ')
            stack.append(c)
    
    while stack:
        output.append(stack.pop() + ' ')
    
    print(''.join(output))

if __name__ == "__main__":
    main()