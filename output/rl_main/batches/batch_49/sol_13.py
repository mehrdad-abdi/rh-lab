def is_Diff(n):
    sum1 = 0
    sum2 = 0
    while n > 0:
        digit = n % 10
        sum1 += digit
        sum2 += (digit * 2) % 10
        n //= 10
    return (sum1 - sum2) % 11 == 0
