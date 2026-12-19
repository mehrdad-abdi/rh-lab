def is_Diff(num):
    sum1 = 0
    sum2 = 0
    for i in range(0, len(str(num))):
        if i % 2 == 0:
            sum1 += int(str(num)[i])
        else:
            sum2 += int(str(num)[i])
    return abs(sum1 - sum2) % 11 == 0
