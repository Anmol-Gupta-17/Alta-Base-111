n = int(input())

a, b = 0, 1

for i in range(n):
    print(a, end=" " if i < n - 1 else "\n")
    a, b = b, a + b
