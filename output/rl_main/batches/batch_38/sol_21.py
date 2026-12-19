def is_Diff(n):
    sum_odd = 0
    sum_even = 0
    while n > 0:
        if n % 2 == 1:
            sum_odd += n % 10
        else:
            sum_even += n % 10
        n //= 10
    return abs(sum_odd - sum_even) % 11 == 0
