def shift(s, stack):
    stack.append(str(s))

def reduce(rule, stack):
    for _ in range(3):
        stack.pop()
    stack.append('S')

def main():
    prod = ["S->aSbS", "S->bSaS", "S->ε"]
    stack = ["$"]
    input_str = input("Enter input (e.g., abab): ")
    input_str += "$"
    
    action = [
        [1, 2, 0, 0],
        [0, 0, 3, 4],
        [0, 0, 5, 5],
        [1, 2, 0, 0],
        [0, 0, 5, 5],
        [0, 0, 0, 0]
    ]
    
    i = 0
    while i < len(input_str):
        s = int(stack[-1])
        if action[s][0] == 1:
            shift(1, stack)
            print("Shift a")
        elif action[s][1] == 2:
            shift(2, stack)
            print("Shift b")
        elif action[s][2] == 3 or action[s][3] == 4:
            reduce(0, stack)
            print("Reduce S->aSbS")
        elif action[s][3] == 5:
            reduce(1, stack)
            print("Reduce S->bSaS")
        elif action[s][2] == 5:
            reduce(2, stack)
            print("Reduce S->epsilon")
        else:
            print("Accept")
            break
        i += 1

if __name__ == "__main__":
    main()