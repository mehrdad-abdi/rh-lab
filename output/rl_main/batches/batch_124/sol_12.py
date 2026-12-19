def is_Diff(n):
    s = str(n)
    sum1 = 0
    sum2 = 0
    for i in range(len(s)):
        if i % 2 == 0:
            sum1 += int(s[i])
        else:
            sum2 += int(s[i])
    return abs(sum1 - sum2) % 11 == 0
