import sys

def main():
    if len(sys.argv) < 4:
        print("Usage: python calculator.py <add|sub|mul|div> <num1> <num2>")
        sys.exit(1)

    op, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])

    if op == "add":
        result = a + b
    elif op == "sub":
        result = a - b
    elif op == "mul":
        result = a * b
    elif op == "div":
        if b == 0:
            print("Error: Division by zero")
            sys.exit(1)
        result = a / b
    else:
        print(f"Unknown operation: {op}")
        sys.exit(1)

    print(f"Result of {op}({a}, {b}) = {result}")

if __name__ == "__main__":
    main()
