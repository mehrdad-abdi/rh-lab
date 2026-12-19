def is_Diff(num):
    sum_odd = 0
    sum_even = 0
    i = 1
    while num > 0:
        digit = num % 10
        if i % 2 == 1:
            sum_odd += digit
        else:
            sum_even += digit
        num //= 10
        i += 1
    return abs(sum_odd - sum_even) % 11 == 0
