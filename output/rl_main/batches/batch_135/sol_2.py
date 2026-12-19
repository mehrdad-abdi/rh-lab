def is_Diff(n):
    str_n = str(n)
    sum_even = sum(int(str_n[i]) for i in range(0, len(str_n), 2))
    sum_odd = sum(int(str_n[i]) for i in range(1, len(str_n), 2))
    return abs(sum_even - sum_odd) % 11 == 0
