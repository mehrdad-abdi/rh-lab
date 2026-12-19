def is_Diff(n):
    sum1 = 0
    sum2 = 0
    for i in range(len(str(n))):
        if i % 2 == 0:
            sum1 += int(str(n)[i])
        else:
            sum2 += int(str(n)[i])
    return abs(sum1 - sum2) % 11 == 0
