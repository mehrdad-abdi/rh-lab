def is_Diff(n):
    while n >= 10:
        n = (n // 10) + (n % 10) * 10
    return n % 11 == 0
