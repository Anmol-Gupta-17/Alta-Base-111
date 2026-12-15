n = int(input())
arr = sorted(set(map(int, input().split())))
print(arr[-2] if len(arr) > 1 else "No second largest element")
