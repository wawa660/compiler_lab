import sys

def match(t, p):
    if p < len(t) and t[p] == t[p]:
        p += 1
    else:
        print("Error")
        sys.exit()
    return p

def F(expr, p):
    if p < len(expr) and expr[p].isdigit():
        p += 1
    elif p < len(expr) and expr[p] == '(':
        p += 1
        p = E(expr, p)
        if p < len(expr) and expr[p] == ')':
            p += 1
        else:
            print("Error")
            sys.exit()
    else:
        print("Error")
        sys.exit()
    return p

def T(expr, p):
    p = F(expr, p)
    while p < len(expr) and expr[p] in '*/':
        p += 1
        p = F(expr, p)
    return p

def E(expr, p):
    p = T(expr, p)
    while p < len(expr) and expr[p] in '+-':
        p += 1
        p = T(expr, p)
    return p

def main():
    expr = input("Enter expression: ")
    p = 0
    p = E(expr, p)
    if p == len(expr):
        print("Valid")
    else:
        print("Error")

if __name__ == "__main__":
    main()