def odd_Equivalent(s, n):
    count = 0
    for i in range(n):
        rotated = s[-1] + s[:-1]
        s = rotated
        if int(rotated, 2) % 2 != 0:
            count += 1
    return count
