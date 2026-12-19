def is_Diff(n):
    digits = [int(d) for d in str(n)]
    sum_odd = sum(digits[i] for i in range(0, len(digits), 2))
    sum_even = sum(digits[i] for i in range(1, len(digits), 2))
    return abs(sum_odd - sum_even) % 11 == 0
