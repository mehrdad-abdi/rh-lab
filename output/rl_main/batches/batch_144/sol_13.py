def is_Diff(num):
    sum_even = 0
    sum_odd = 0
    for i in range(0, len(str(num)), 2):
        sum_even += int(str(num)[i])
    for i in range(1, len(str(num)), 2):
        sum_odd += int(str(num)[i])
    return abs(sum_even - sum_odd) % 11 == 0
