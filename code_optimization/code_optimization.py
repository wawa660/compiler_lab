def constant_folding():
    print("Optimization: Constant Folding")
    print("t1 = 5 + 10 => t1 = 15")

def dead_code_elimination():
    print("Optimization: Dead Code Elimination")
    print("Removed unreachable code")

def common_subexpr():
    print("Optimization: Common Subexpression Elimination")
    print("t1 = a + b; t2 = a + b => t2 = t1")

def main():
    constant_folding()
    dead_code_elimination()
    common_subexpr()

if __name__ == "__main__":
    main()