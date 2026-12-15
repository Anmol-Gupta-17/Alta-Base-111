"""Menu-driven program that combines several small, reusable functions."""

import math


def is_prime(n: int) -> bool:
    """Return True if n is prime. Checks divisors only up to sqrt(n)."""
    if n < 2:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True


def is_palindrome(n: int) -> bool:
    """Return True if n reads the same backward, using only arithmetic."""
    if n < 0:
        return False
    original, reversed_num = n, 0
    while n > 0:
        reversed_num = reversed_num * 10 + n % 10
        n //= 10
    return original == reversed_num


def factorial(n: int) -> int:
    """Return n! computed iteratively. n must be >= 0."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def fibonacci(n: int) -> list:
    """Return the first n Fibonacci numbers (0, 1, 1, 2, ...)."""
    terms, a, b = [], 0, 1
    for _ in range(n):
        terms.append(a)
        a, b = b, a + b
    return terms


def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor using Euclid's algorithm."""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def read_int(prompt: str) -> int:
    """Read an integer from input, raising ValueError if it is invalid."""
    return int(input(prompt).strip())


def show_menu() -> None:
    """Print the list of menu options."""
    print("\n===== MENU =====")
    print("1. Check Prime")
    print("2. Check Palindrome")
    print("3. Factorial")
    print("4. Fibonacci Series")
    print("5. GCD of Two Numbers")
    print("6. Exit")


def main() -> None:
    """Run the menu loop until the user chooses Exit or input ends."""
    while True:
        show_menu()
        try:
            choice = read_int("Enter your choice: ")
        except ValueError:
            print("Invalid choice. Please enter a number from 1 to 6.")
            continue
        except EOFError:
            break

        try:
            if choice == 1:
                n = read_int("Enter a number: ")
                print(f"{n} is a Prime Number" if is_prime(n)
                      else f"{n} is not a Prime Number")

            elif choice == 2:
                n = read_int("Enter a number: ")
                print("Palindrome" if is_palindrome(n) else "Not Palindrome")

            elif choice == 3:
                n = read_int("Enter a number: ")
                print(f"{n}! = {factorial(n)}")

            elif choice == 4:
                n = read_int("Enter number of terms: ")
                if n < 1:
                    print("Error: Number of terms must be at least 1")
                else:
                    print(*fibonacci(n))

            elif choice == 5:
                a = read_int("Enter first number: ")
                b = read_int("Enter second number: ")
                print(f"GCD of {a} and {b} = {gcd(a, b)}")

            elif choice == 6:
                print("Exiting program. Goodbye!")
                break

            else:
                print("Invalid choice. Please enter a number from 1 to 6.")

        except ValueError as err:
            # Covers non-numeric input and factorial of a negative number.
            msg = str(err)
            print(f"Error: {msg}" if "Factorial" in msg else "Error: Invalid number")
        except EOFError:
            break


if __name__ == "__main__":
    main()
