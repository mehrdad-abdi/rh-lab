def is_Diff(n):
    n = abs(n)
    sum1 = 0
    sum2 = 0
    while n > 0:
        last_digit = n % 10
        if last_digit % 2 == 0:
            sum1 += last_digit
        else:
            sum2 += last_digit
        n //= 10
    return sum1 % 11 == sum2 % 11
