import sys

# Reads all input, so the numbers and operator can be on one line or separate lines
a, b, op = sys.stdin.read().split()
a, b = float(a), float(b)

match op:
    case '+':
        print(f"{a:g} + {b:g} = {a + b:g}")

    case '-':
        print(f"{a:g} - {b:g} = {a - b:g}")

    case '*':
        print(f"{a:g} * {b:g} = {a * b:g}")

    case '/':
        if b == 0:
            print("Error: Division by zero is not allowed")
        else:
            print(f"{a:g} / {b:g} = {a / b:g}")

    case '%':
        if b == 0:
            print("Error: Modulo by zero is not allowed")
        else:
            print(f"{a:g} % {b:g} = {a % b:g}")

    case _:
        print(f"Error: Invalid operator '{op}'")
