def is_Diff(n):
    n_str = str(n)
    n_sum = sum(int(d) for d in n_str)
    return n_sum % 11 == 0
