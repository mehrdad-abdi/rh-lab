def is_Diff(n):
    sum1 = 0
    sum2 = 0
    temp = n
    while temp > 0:
        digit = temp % 10
        sum1 += digit
        if sum1 > 9:
            sum1 = sum(sum1)
        temp //= 10
    temp = n
    while temp > 0:
        digit = temp % 10
        sum2 += digit
        if sum2 > 9:
            sum2 = sum(sum2)
        temp //= 10
    return (sum1 - sum2) % 11 == 0
