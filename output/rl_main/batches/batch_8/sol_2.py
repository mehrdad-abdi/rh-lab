def is_Diff(num):
    sum_odd = sum(int(digit) for i, digit in enumerate(str(num)) if i % 2 != 0)
    sum_even = sum(int(digit) for i, digit in enumerate(str(num)) if i % 2 == 0)
    return (sum_odd - sum_even) % 11 == 0
