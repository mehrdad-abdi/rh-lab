def is_Diff(num):
    temp = 0
    while num > 0:
        temp += num % 10
        num //= 10
    return temp % 11 == 0
