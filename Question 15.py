import math

n = int(input())

is_prime = True

for i in range(2, math.isqrt(n) + 1):
    if n % i == 0:
        is_prime = False
        break

if is_prime:
    print(f"{n} is a Prime Number")
else:
    print(f"{n} is not a Prime Number")
