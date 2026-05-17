import sys
import re

def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], 'r') as f:
            data = f.read()
    else:
        print("Enter strings: ", end="")
        data = sys.stdin.read()
    
    for word in re.findall(r'[a-zA-Z]+', data):
        print(f"Word: {word}, Length: {len(word)}")

if __name__ == "__main__":
    main()