def is_Diff(n):
    digits = [int(d) for d in str(n)]
    sum_even = sum(digits[i] for i in range(len(digits)) if i % 2 == 0)
    sum_odd = sum(digits[i] for i in range(len(digits)) if i % 2 != 0)
    return (sum_even - sum_odd) % 11 == 0
