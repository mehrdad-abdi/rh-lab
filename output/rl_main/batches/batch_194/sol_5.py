def is_Diff(n):
    digits = [int(d) for d in str(n)]
    sum_even = 0
    sum_odd = 0
    for i in range(len(digits)):
        if i % 2 == 0:
            sum_even += digits[i]
        else:
            sum_odd += digits[i]
    return (sum_even - sum_odd) % 11 == 0
