import sys
from lexer import read_file, tokenize
from parser import parse
from interpreter import execute

def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py <file.moz>")
        print("Example: python main.py examples/hello.moz")
        return

    filename = sys.argv[1]
    
    if not filename.endswith('.moz'):
        print("Error: File must have .moz extension")
        return

    try:
        lines = read_file(filename)
        tokens = tokenize(lines)
        program = parse(tokens)
        execute(program)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()