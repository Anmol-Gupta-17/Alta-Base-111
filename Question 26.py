n = int(input())
arr = list(map(int, input().split()))
q = int(input())

for _ in range(q):
    parts = input().split()
    i = int(parts[1])
    if parts[0] == "GET":
        print(arr[i] if 0 <= i < n else "Error: index out of bounds")
    elif parts[0] == "SET":
        if 0 <= i < n:
            arr[i] = int(parts[2])
        else:
            print("Error: index out of bounds")

print(arr)
