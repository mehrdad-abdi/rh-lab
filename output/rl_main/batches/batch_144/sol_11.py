def is_Diff(n):
    s = str(n)
    sum_odd = 0
    sum_even = 0
    for i in range(len(s)):
        if i % 2 == 0:
            sum_even += int(s[i])
        else:
            sum_odd += int(s[i])
    return abs(sum_even - sum_odd) % 11 == 0
