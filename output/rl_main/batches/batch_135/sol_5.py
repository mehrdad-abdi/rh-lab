def is_Diff(n):
    sum_even = sum(int(digit) for i, digit in enumerate(str(n)) if i % 2 == 0)
    sum_odd = sum(int(digit) for i, digit in enumerate(str(n)) if i % 2 != 0)
    return abs(sum_even - sum_odd) % 11 == 0
