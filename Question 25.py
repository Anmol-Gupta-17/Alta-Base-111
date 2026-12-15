"""Declare an array (list), fill it from input, and print it."""


def read_array() -> list:
    """Read N, then N space-separated integers, and return them as a list.

    Raises:
        ValueError: If N is negative, a value is not an integer,
                    or the number of values does not match N.
    """
    n = int(input().strip())
    if n < 0:
        raise ValueError("Size cannot be negative")

    values = [int(token) for token in input().split()] if n > 0 else []
    if len(values) != n:
        raise ValueError("Number of elements does not match N")
    return values


def print_array(arr: list) -> None:
    """Print the elements on one line separated by spaces."""
    if not arr:
        print("Array is empty")
    else:
        print(*arr)


def main() -> None:
    """Read the array from input and print it."""
    try:
        arr = read_array()
    except (ValueError, EOFError):
        print("Error: Invalid input")
        return
    print_array(arr)


if __name__ == "__main__":
    main()
