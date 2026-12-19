def is_Diff(number):
    s = str(number)
    sum1 = sum(int(s[i]) for i in range(0, len(s), 2))
    sum2 = sum(int(s[i]) for i in range(1, len(s), 2))
    return (sum1 - sum2) % 11 == 0
