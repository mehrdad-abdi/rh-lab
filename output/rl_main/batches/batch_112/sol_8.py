def is_Diff(num):
    sum_even = 0
    sum_odd = 0
    for i in range(len(str(num))):
        if i % 2 == 0:
            sum_even += int(str(num)[i])
        else:
            sum_odd += int(str(num)[i])
    return abs(sum_even - sum_odd) % 11 == 0
