def is_Diff(n):
    while n > 9:
        n = sum(int(digit) for digit in str(n))
    return n % 11 == 0
