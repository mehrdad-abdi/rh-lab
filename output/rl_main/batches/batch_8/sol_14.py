def odd_Equivalent(s, n):
    length = len(s)
    total = 0
    for i in range(n):
        rotated = s[-1] + s[:-1]
        if rotated.count('1') % 2 != 0:
            total += 1
    return total
