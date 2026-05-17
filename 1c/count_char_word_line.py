import sys
import re

def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], 'r') as f:
            data = f.read()
    else:
        print("Enter input: ", end="")
        data = sys.stdin.read()
    
    chars = len(data)
    words = len(re.findall(r'[a-zA-Z0-9_]+', data))
    lines = data.count('\n')
    
    print(f"Characters: {chars}, Words: {words}, Lines: {lines}")

if __name__ == "__main__":
    main()