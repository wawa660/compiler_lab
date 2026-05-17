def gen_tac(a, op, b, res):
    print(f"{res} = {a} {op} {b}")

def main():
    r = 't'
    gen_tac('a', '+', 'b', r)

if __name__ == "__main__":
    main()