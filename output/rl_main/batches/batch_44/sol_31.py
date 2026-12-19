def odd_Equivalent(s, n):
    total = 0
    for _ in range(n):
        s = s[-1] + s[:-1]
        if int(s, 2) % 2 != 0:
            total += 1
    return total
