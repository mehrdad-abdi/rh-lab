def is_Diff(n):
    s = str(n)
    total = sum(int(s[i]) * (i % 2 + 1) for i in range(len(s)))
    return total % 11 == 0
