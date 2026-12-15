n = int(input())

original = n
reversed_num = 0

if n >= 0:
    while n > 0:
        digit = n % 10
        reversed_num = reversed_num * 10 + digit
        n //= 10

    if original == reversed_num:
        print("Palindrome")
    else:
        print("Not Palindrome")
else:
    print("Not Palindrome")
