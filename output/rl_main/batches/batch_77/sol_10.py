def is_Diff(n):
    sum1 = sum(int(digit) for i, digit in enumerate(str(n), start=1) if i % 2 == 1)
    sum2 = sum(int(digit) for i, digit in enumerate(str(n), start=1) if i % 2 == 0)
    return (sum1 - sum2) % 11 == 0
