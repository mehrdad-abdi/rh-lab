def is_Diff(n):
    s = str(n)
    sum_even = sum(int(s[i]) for i in range(0, len(s), 2))
    sum_odd = sum(int(s[i]) for i in range(1, len(s), 2))
    return (sum_even - sum_odd) % 11 == 0
