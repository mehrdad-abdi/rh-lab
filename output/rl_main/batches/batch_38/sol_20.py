def is_Diff(n):
    s = sum(int(digit) for digit in str(n))
    return s % 11 == 0
