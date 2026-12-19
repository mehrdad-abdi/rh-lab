def is_Diff(n):
    sum_even = sum(int(d) for i, d in enumerate(str(n)) if i % 2 == 0)
    sum_odd = sum(int(d) for i, d in enumerate(str(n)) if i % 2 != 0)
    return (sum_even - sum_odd) % 11 == 0
