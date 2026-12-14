# taking input from user, one number per line
a = int(input())
b = int(input())
c = int(input())

# checking which number is the largest
if a > b:
    if a > c:
        print("The largest number is:", a)
    else:
        print("The largest number is:", c)
else:
    if b > c:
        print("The largest number is:", b)
    else:
        print("The largest number is:", c)
