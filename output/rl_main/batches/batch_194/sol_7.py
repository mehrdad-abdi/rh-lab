def is_Diff(n):
    s = str(n)
    total = 0
    for i in range(len(s)):
        total += int(s[i]) * (2 if i % 2 == 0 else 1)
    return total % 11 == 0
