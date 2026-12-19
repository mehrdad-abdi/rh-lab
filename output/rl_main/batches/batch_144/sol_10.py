def is_Diff(n):
    sum_even = 0
    sum_odd = 0
    for i in range(len(str(n))):
        if i % 2 == 0:
            sum_even += int(str(n)[i])
        else:
            sum_odd += int(str(n)[i])
    return abs(sum_even - sum_odd) % 11 == 0
