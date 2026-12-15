day, month, year = map(int, input().split())

if year < 1:
    print("INVALID DATE: Year must be positive")
elif month < 1 or month > 12:
    print("INVALID DATE: Month must be between 1 and 12")
else:
    if month == 2:
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            max_days = 29
        else:
            max_days = 28
    elif month in (4, 6, 9, 11):
        max_days = 30
    else:
        max_days = 31

    if day < 1 or day > max_days:
        print(f"INVALID DATE: Day must be between 1 and {max_days} for this month")
    else:
        print("VALID DATE")
