def gen_code(op, a, b, r):
    print(f"{op} {r}, {a}, {b}")

def main():
    print("Code Generation:")
    gen_code("ADD", 'a', 'b', 't1')
    gen_code("SUB", 't1', 'c', 't2')
    gen_code("MUL", 't2', 'd', 't3')
    print("MOV t3, [result]")

if __name__ == "__main__":
    main()