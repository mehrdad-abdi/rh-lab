def is_Diff(n):
    sum_odd = 0
    sum_even = 0
    for i in range(len(str(n))):
        if i % 2 == 0:
            sum_even += int(str(n)[i])
        else:
            sum_odd += int(str(n)[i])
    return (sum_odd - sum_even) % 11 == 0
