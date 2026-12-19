def is_Diff(num):
    sum1 = 0
    sum2 = 0
    for i in range(0, len(str(num)), 2):
        sum1 += int(str(num)[i])
    for i in range(1, len(str(num)), 2):
        sum2 += int(str(num)[i])
    return sum1 != sum2
