def is_Diff(n):
    s = str(n)
    sum_even = 0
    sum_odd = 0
    for i in range(len(s)):
        if i % 2 == 0:
            sum_even += int(s[i])
        else:
            sum_odd += int(s[i])
    return (sum_odd - sum_even) % 11 == 0
