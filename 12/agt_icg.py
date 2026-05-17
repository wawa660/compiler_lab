def print_code():
    code = [
        "t1 = a + b",
        "t2 = t1 - c",
        "t3 = t2 * d",
        "t4 = t3 / e",
        "t5 = t4 + f"
    ]
    print("Intermediate Code:")
    for i, line in enumerate(code, 1):
        print(f"{i}: {line}")

def optimize():
    print("\nOptimized (constant folding):")
    print("t1 = a + b")
    print("t2 = t1 - c")
    print("t3 = t2 * d")

def main():
    print_code()
    optimize()

if __name__ == "__main__":
    main()