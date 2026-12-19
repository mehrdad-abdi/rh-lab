def is_Diff(n):
    sum1, sum2 = 0, 0
    while n > 0:
        last_digit = n % 10
        sum1 += last_digit
        if len(str(n)) % 2 != 0:
            sum2 += last_digit
        n //= 10
    return sum1 % 11 == sum2 % 11
