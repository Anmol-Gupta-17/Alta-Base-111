numbers = input().split()

total = 0

for token in numbers:
    num = int(token)
    if num <= 0:
        break
    total += num

print(total)
