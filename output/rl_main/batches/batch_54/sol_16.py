def is_Diff(n):
    sum_even = 0
    sum_odd = 0
    for i in range(0, len(str(n)), 2):
        sum_even += int(str(n)[i])
    for i in range(1, len(str(n)), 2):
        sum_odd += int(str(n)[i])
    return abs(sum_even - sum_odd) % 11 == 0
