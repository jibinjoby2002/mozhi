from lexer import read_file, tokenize
from parser import parse
from interpreter import execute, variables

def debug_loop():
    print("🔍 Debugging Loop...")
    print("=" * 50)
    
    # Reset variables
    global variables
    variables = {}
    
    # Test with countdown
    code = """
5 count il vekkuka
avarthikkuka count > 0
    parayu count
    count - 1 count il vekkuka
avasanam
parayu "Blast off!"
"""
    
    print("📄 Code:")
    print(code)
    print("=" * 50)
    
    # Write to temp file
    with open("temp_countdown.moz", "w", encoding="utf-8") as f:
        f.write(code.strip())
    
    # Execute
    lines = read_file("temp_countdown.moz")
    print("📝 Lines:", lines)
    
    tokens = tokenize(lines)
    print("🔤 Tokens:", tokens)
    
    program = parse(tokens)
    print("🌳 Program nodes:", program)
    print("=" * 50)
    
    print("📤 Output:")
    execute(program)
    
    print("\n📊 Final variables:", variables)
    print("=" * 50)

if __name__ == "__main__":
    debug_loop()