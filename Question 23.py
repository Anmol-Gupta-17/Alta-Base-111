from typing import overload


@overload
def add(a: int, b: int) -> int: ...
@overload
def add(a: float, b: float) -> float: ...


def add(a, b):
    """Add two numbers, returning an int for int + int and a float otherwise.

    Args:
        a: First operand (int or float).
        b: Second operand (int or float).

    Returns:
        int if both operands are ints, otherwise float.

    Raises:
        TypeError: If either operand is not an int or float.
    """
    for x in (a, b):
        if isinstance(x, bool) or not isinstance(x, (int, float)):
            raise TypeError(f"Unsupported operand type: {type(x).__name__}")

    if isinstance(a, int) and isinstance(b, int):
        return a + b              # int version
    return float(a) + float(b)    # float version


def parse_number(token: str):
    """Convert a string to int if possible, otherwise to float."""
    try:
        return int(token)
    except ValueError:
        return float(token)       # raises ValueError if not a number


def main() -> None:
    tokens = input().split()
    if len(tokens) != 2:
        print("Error: Please enter exactly two numbers")
        return

    try:
        a, b = parse_number(tokens[0]), parse_number(tokens[1])
    except ValueError:
        print("Error: Invalid number")
        return

    print(add(a, b))


if __name__ == "__main__":
    main()
