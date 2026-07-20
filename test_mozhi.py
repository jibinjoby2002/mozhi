import sys
from lexer import read_file, tokenize
from parser import parse
from interpreter import execute

def run_test(filename, expected_output=None):
    """Run a single test file"""
    print(f"\n=== Testing {filename} ===")
    try:
        lines = read_file(filename)
        tokens = tokenize(lines)
        program = parse(tokens)
        execute(program)
        print("✓ Test passed")
    except Exception as e:
        print(f"✗ Test failed: {e}")

def test_all():
    """Run all test cases"""
    tests = [
        "examples/hello.moz",
        "examples/variables.moz",
        "examples/if.moz",
        "examples/loop.moz"
    ]
    
    for test in tests:
        try:
            run_test(test)
        except FileNotFoundError:
            print(f"Test file not found: {test}")

if __name__ == "__main__":
    test_all()