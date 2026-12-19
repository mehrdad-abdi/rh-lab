def is_Diff(n):
    str_n = str(n)
    sum_odd = 0
    sum_even = 0
    for i in range(len(str_n)):
        if i % 2 == 0:
            sum_even += int(str_n[i])
        else:
            sum_odd += int(str_n[i])
    return abs(sum_odd - sum_even) % 11 == 0
