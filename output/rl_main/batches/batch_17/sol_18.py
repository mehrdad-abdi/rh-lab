def is_Diff(n):
    s = str(n)
    length = len(s)
    sum_odd = 0
    sum_even = 0
    for i in range(length):
        if i % 2 == 0:
            sum_even += int(s[i])
        else:
            sum_odd += int(s[i])
    return sum_odd == sum_even * 2
