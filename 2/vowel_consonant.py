import sys
import re

def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], 'r') as f:
            data = f.read()
    else:
        print("Enter input: ", end="")
        data = sys.stdin.read()
    
    vowels = len(re.findall(r'[aAeEiIoOuU]', data))
    consonants = len(re.findall(r'[b-zB-Z]', data))
    
    print(f"Vowels: {vowels}, Consonants: {consonants}")

if __name__ == "__main__":
    main()