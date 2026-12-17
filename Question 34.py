import sys
from typing import List


def reverse_array(arr: List[int]) -> List[int]:
    """
    Reverses a list of integers in-place using the two-pointer approach.

    Args:
        arr: The list of integers to be reversed.

    Returns:
        The same list object, mutated with elements in reversed order.

    Time Complexity:
        O(n) — each pair of elements is swapped exactly once (n // 2 swaps).
    Space Complexity:
        O(1) — modifies the array in-place without allocating extra memory.
    """
    left = 0
    right = len(arr) - 1

    while left < right:
        # Swap elements at the left and right pointers
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1

    return arr


def solve() -> None:
    """
    Reads input from stdin, reverses the array, and prints the result to stdout.

    Supported Input Formats:
        - Format A: First token/line is N (array size), followed by N integers.
        - Format B: Space-separated integers on a single line (no N provided).
    """
    tokens = sys.stdin.read().split()

    # Edge case: Empty input
    if not tokens:
        return

    try:
        # Check if the first token is a count N matching the remaining tokens
        if len(tokens) > 1 and int(tokens[0]) == len(tokens) - 1:
            n = int(tokens[0])
            arr = [int(x) for x in tokens[1 : n + 1]]
        else:
            # Handle input without a leading size N (e.g., "1 2 3 4 5")
            arr = [int(x) for x in tokens]
    except ValueError as err:
        sys.stderr.write(f"Invalid input: expected integers. ({err})\n")
        return

    reverse_array(arr)
    print(" ".join(map(str, arr)))


if __name__ == "__main__":
    solve()
