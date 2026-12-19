def is_Diff(num):
    num_str = str(num)
    sum1 = 0
    sum2 = 0
    for i in range(len(num_str)):
        if i % 2 == 0:
            sum1 += int(num_str[i])
        else:
            sum2 += int(num_str[i])
    return abs(sum1 - sum2) % 11 == 0
